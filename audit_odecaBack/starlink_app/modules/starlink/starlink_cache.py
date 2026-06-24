"""
starlink_cache.py
-----------------
Couche de cache et de fusion pour stabiliser les données Starlink.

Principe :
  - Un état "golden" est maintenu en mémoire (+ Django cache en backup).
  - Chaque nouveau batch est mergé dans cet état : on ne supprime jamais
    un kit vu récemment, on met juste à jour ses données.
  - Un kit est considéré offline seulement s'il n'a pas été vu depuis
    OFFLINE_THRESHOLD_SECONDS secondes.
  - Les vues Django appellent get_stable_data() au lieu de fetch() directement.
"""

import time
import logging
import threading
from datetime import datetime
from typing import Dict, List, Optional

import requests
from django.core.cache import cache

logger = logging.getLogger(__name__)

# ── Tunables ────────────────────────────────────────────────────────────────

STARLINK_ENDPOINT      = "https://apps.mediabox.bi:8030/starlink/telemetry/stream_v2_001/"
OFFLINE_THRESHOLD_SECONDS = 120   # Un kit absent depuis 2 min → offline
CACHE_KEY_STATE        = "starlink_golden_state"
CACHE_TTL_SECONDS      = 300      # Django cache TTL (backup)
FETCH_INTERVAL_SECONDS = 20       # Intervalle minimum entre deux fetchs
MAX_BATCH_SIZE         = 1000
MAX_LINGER_MS          = 15000

# ── État global (in-process) ────────────────────────────────────────────────

_lock        = threading.Lock()
_golden_state: Dict = {}          # {device_id: terminal_dict}
_router_state: Dict = {}          # {f"{dish_id}_{router_id}": router_dict}
_ip_state: Dict     = {}          # {device_id: ip_alloc_dict}
_last_fetch: float  = 0.0
_column_names: Dict = {}          # Sauvegarde des colonnes pour re-parser


# ── Fetch brut ───────────────────────────────────────────────────────────────

def _fetch_raw() -> Optional[Dict]:
    """Appel HTTP vers le proxy Starlink."""
    try:
        resp = requests.post(
            STARLINK_ENDPOINT,
            json={"batchSize": MAX_BATCH_SIZE, "maxLingerMs": MAX_LINGER_MS},
            timeout=35,
        )
        if resp.status_code == 200:
            return resp.json()
        logger.warning("Starlink HTTP %s: %s", resp.status_code, resp.text[:200])
    except Exception as exc:
        logger.error("Starlink fetch error: %s", exc)
    return None


# ── Parse ────────────────────────────────────────────────────────────────────

def _parse_raw(data: Dict) -> Dict:
    """
    Transforme le payload brut en listes typées, exactement comme
    parse_telemetry_data() dans views.py, mais stocke aussi les colonnes.
    """
    global _column_names

    if not data or "data" not in data:
        return {"user_terminals": [], "routers": [], "ip_allocs": []}

    values       = data["data"].get("values", [])
    column_names = data["data"].get("columnNamesByDeviceType", {})

    # Mémoriser les colonnes pour d'éventuels re-parse ultérieurs
    if column_names:
        _column_names.update(column_names)

    result: Dict = {"user_terminals": [], "routers": [], "ip_allocs": []}

    for row in values:
        if not row:
            continue
        device_type = row[0]

        if device_type == "u":
            obj = {col: (row[i] if i < len(row) else None)
                   for i, col in enumerate(_column_names.get("u", []))}
            result["user_terminals"].append(obj)

        elif device_type == "r":
            obj = {col: (row[i] if i < len(row) else None)
                   for i, col in enumerate(_column_names.get("r", []))}
            result["routers"].append(obj)

        elif device_type == "i":
            obj = {col: (row[i] if i < len(row) else None)
                   for i, col in enumerate(_column_names.get("i", []))}
            result["ip_allocs"].append(obj)

    return result


# ── Merge ────────────────────────────────────────────────────────────────────

def _merge_into_state(parsed: Dict) -> None:
    """
    Merge un batch parsé dans l'état golden.
    Règle : un enregistrement plus récent (UtcTimestampNs plus grand)
    remplace l'ancien pour le même DeviceId / clé.
    """
    global _golden_state, _router_state, _ip_state

    # Terminaux
    for terminal in parsed.get("user_terminals", []):
        dev_id = terminal.get("DeviceId")
        if not dev_id:
            continue
        ts = terminal.get("UtcTimestampNs", 0) or 0
        existing_ts = (_golden_state.get(dev_id) or {}).get("UtcTimestampNs", 0) or 0
        if ts >= existing_ts:
            terminal["_seen_at"] = time.time()   # horodatage local
            _golden_state[dev_id] = terminal

    # Routeurs
    for router in parsed.get("routers", []):
        dish_id   = router.get("DishId")
        router_id = router.get("DeviceId")
        if not dish_id or not router_id:
            continue
        key = f"{dish_id}_{router_id}"
        ts  = router.get("UtcTimestampNs", 0) or 0
        existing_ts = (_router_state.get(key) or {}).get("UtcTimestampNs", 0) or 0
        if ts >= existing_ts:
            router["_seen_at"] = time.time()
            _router_state[key] = router

    # IP allocs
    for ip in parsed.get("ip_allocs", []):
        dev_id = (ip.get("DeviceId") or "").replace("ip-", "")
        if dev_id:
            ip["_seen_at"] = time.time()
            _ip_state[dev_id] = ip


# ── Pruning ───────────────────────────────────────────────────────────────────

def _prune_old_entries() -> None:
    """
    Marque les entrées comme offline si elles n'ont pas été vues
    depuis OFFLINE_THRESHOLD_SECONDS, mais ne les supprime PAS
    (elles restent visibles avec status=offline).
    """
    now = time.time()
    cutoff = now - OFFLINE_THRESHOLD_SECONDS

    for terminal in _golden_state.values():
        if terminal.get("_seen_at", 0) < cutoff:
            # Forcer uptime = 0 pour que get_kit_status() retourne offline
            terminal["_stale"] = True
        else:
            terminal.pop("_stale", None)


# ── API publique ──────────────────────────────────────────────────────────────

def refresh_state(force: bool = False) -> bool:
    """
    Récupère un nouveau batch et le merge dans l'état golden.
    Retourne True si le fetch a réussi.
    Respecte FETCH_INTERVAL_SECONDS pour éviter le flood.
    """
    global _last_fetch

    now = time.time()
    if not force and (now - _last_fetch) < FETCH_INTERVAL_SECONDS:
        return True   # Pas encore le moment, état déjà frais

    raw = _fetch_raw()
    if not raw:
        return False

    parsed = _parse_raw(raw)

    with _lock:
        _merge_into_state(parsed)
        _prune_old_entries()
        _last_fetch = time.time()

    return True


def get_stable_data() -> Dict:
    """
    Retourne un snapshot de l'état golden, utilisable comme remplacement
    drop-in de api.fetch() dans toutes les vues.

    Tente un refresh si les données sont périmées ; si le fetch échoue,
    retourne l'état précédent (dégradé mais stable).
    """
    refresh_state()   # No-op si fetch trop récent

    with _lock:
        # Construire les listes à partir de l'état golden
        terminals = []
        for terminal in _golden_state.values():
            t = dict(terminal)
            if t.get("_stale"):
                # Simuler un terminal offline
                t["Uptime"]        = 0
                t["SignalQuality"] = 0
            terminals.append(t)

        # Agréger les routeurs par DishId (garder le plus récent par clé)
        routers = list(_router_state.values())

        ip_allocs = list(_ip_state.values())

    return {
        "user_terminals": terminals,
        "routers":        routers,
        "ip_allocs":      ip_allocs,
        "metadata":       {
            "source":     "golden_state",
            "last_fetch": datetime.fromtimestamp(_last_fetch).isoformat() if _last_fetch else None,
            "terminals":  len(terminals),
            "routers":    len(routers),
        },
        "raw_timestamp": datetime.now().isoformat(),
    }


def get_state_info() -> Dict:
    """Méta-infos sur l'état du cache (utile pour un endpoint /health)."""
    now = time.time()
    stale_count = sum(1 for t in _golden_state.values() if t.get("_stale"))
    return {
        "total_terminals_cached": len(_golden_state),
        "stale_terminals":        stale_count,
        "total_routers_cached":   len(_router_state),
        "last_fetch_seconds_ago": round(now - _last_fetch, 1) if _last_fetch else None,
        "fetch_interval":         FETCH_INTERVAL_SECONDS,
        "offline_threshold":      OFFLINE_THRESHOLD_SECONDS,
    }


# ── Adaptateur StarlinkAPI ────────────────────────────────────────────────────
# Permet de remplacer StarlinkAPI().fetch() par un simple appel à get_stable_data()
# sans toucher aux vues existantes.
"""
starlink_cache.py
-----------------
Couche de cache et de fusion pour stabiliser les données Starlink.

Principe :
  - Un état "golden" est maintenu en mémoire (+ Django cache en backup).
  - Chaque nouveau batch est mergé dans cet état : on ne supprime jamais
    un kit vu récemment, on met juste à jour ses données.
  - Un kit est considéré offline seulement s'il n'a pas été vu depuis
    OFFLINE_THRESHOLD_SECONDS secondes.
  - Les vues Django appellent get_stable_data() au lieu de fetch() directement.
"""

import time
import logging
import threading
from datetime import datetime
from typing import Dict, List, Optional

import requests
from django.core.cache import cache

logger = logging.getLogger(__name__)

# ── Tunables ────────────────────────────────────────────────────────────────

STARLINK_ENDPOINT      = "https://apps.mediabox.bi:8030/starlink/telemetry/stream_v2_001/"
OFFLINE_THRESHOLD_SECONDS = 120   # Un kit absent depuis 2 min → offline
CACHE_KEY_STATE        = "starlink_golden_state"
CACHE_TTL_SECONDS      = 300      # Django cache TTL (backup)
FETCH_INTERVAL_SECONDS = 20       # Intervalle minimum entre deux fetchs
MAX_BATCH_SIZE         = 1000
MAX_LINGER_MS          = 15000

# ── État global (in-process) ────────────────────────────────────────────────

_lock        = threading.Lock()
_golden_state: Dict = {}          # {device_id: terminal_dict}
_router_state: Dict = {}          # {f"{dish_id}_{router_id}": router_dict}
_ip_state: Dict     = {}          # {device_id: ip_alloc_dict}
_last_fetch: float  = 0.0
_column_names: Dict = {}          # Sauvegarde des colonnes pour re-parser


# ── Fetch brut ───────────────────────────────────────────────────────────────

def _fetch_raw() -> Optional[Dict]:
    """Appel HTTP vers le proxy Starlink."""
    try:
        resp = requests.post(
            STARLINK_ENDPOINT,
            json={"batchSize": MAX_BATCH_SIZE, "maxLingerMs": MAX_LINGER_MS},
            timeout=35,
        )
        if resp.status_code == 200:
            return resp.json()
        logger.warning("Starlink HTTP %s: %s", resp.status_code, resp.text[:200])
    except Exception as exc:
        logger.error("Starlink fetch error: %s", exc)
    return None


# ── Parse ────────────────────────────────────────────────────────────────────

def _parse_raw(data: Dict) -> Dict:
    """
    Transforme le payload brut en listes typées, exactement comme
    parse_telemetry_data() dans views.py, mais stocke aussi les colonnes.
    """
    global _column_names

    if not data or "data" not in data:
        return {"user_terminals": [], "routers": [], "ip_allocs": []}

    values       = data["data"].get("values", [])
    column_names = data["data"].get("columnNamesByDeviceType", {})

    # Mémoriser les colonnes pour d'éventuels re-parse ultérieurs
    if column_names:
        _column_names.update(column_names)

    result: Dict = {"user_terminals": [], "routers": [], "ip_allocs": []}

    for row in values:
        if not row:
            continue
        device_type = row[0]

        if device_type == "u":
            obj = {col: (row[i] if i < len(row) else None)
                   for i, col in enumerate(_column_names.get("u", []))}
            result["user_terminals"].append(obj)

        elif device_type == "r":
            obj = {col: (row[i] if i < len(row) else None)
                   for i, col in enumerate(_column_names.get("r", []))}
            result["routers"].append(obj)

        elif device_type == "i":
            obj = {col: (row[i] if i < len(row) else None)
                   for i, col in enumerate(_column_names.get("i", []))}
            result["ip_allocs"].append(obj)

    return result


# ── Merge ────────────────────────────────────────────────────────────────────

def _merge_into_state(parsed: Dict) -> None:
    """
    Merge un batch parsé dans l'état golden.
    Règle : un enregistrement plus récent (UtcTimestampNs plus grand)
    remplace l'ancien pour le même DeviceId / clé.
    """
    global _golden_state, _router_state, _ip_state

    # Terminaux
    for terminal in parsed.get("user_terminals", []):
        dev_id = terminal.get("DeviceId")
        if not dev_id:
            continue
        ts = terminal.get("UtcTimestampNs", 0) or 0
        existing_ts = (_golden_state.get(dev_id) or {}).get("UtcTimestampNs", 0) or 0
        if ts >= existing_ts:
            terminal["_seen_at"] = time.time()   # horodatage local
            _golden_state[dev_id] = terminal

    # Routeurs
    for router in parsed.get("routers", []):
        dish_id   = router.get("DishId")
        router_id = router.get("DeviceId")
        if not dish_id or not router_id:
            continue
        key = f"{dish_id}_{router_id}"
        ts  = router.get("UtcTimestampNs", 0) or 0
        existing_ts = (_router_state.get(key) or {}).get("UtcTimestampNs", 0) or 0
        if ts >= existing_ts:
            router["_seen_at"] = time.time()
            _router_state[key] = router

    # IP allocs
    for ip in parsed.get("ip_allocs", []):
        dev_id = (ip.get("DeviceId") or "").replace("ip-", "")
        if dev_id:
            ip["_seen_at"] = time.time()
            _ip_state[dev_id] = ip


# ── Pruning ───────────────────────────────────────────────────────────────────

def _prune_old_entries() -> None:
    """
    Marque les entrées comme offline si elles n'ont pas été vues
    depuis OFFLINE_THRESHOLD_SECONDS, mais ne les supprime PAS
    (elles restent visibles avec status=offline).
    """
    now = time.time()
    cutoff = now - OFFLINE_THRESHOLD_SECONDS

    for terminal in _golden_state.values():
        if terminal.get("_seen_at", 0) < cutoff:
            # Forcer uptime = 0 pour que get_kit_status() retourne offline
            terminal["_stale"] = True
        else:
            terminal.pop("_stale", None)


# ── API publique ──────────────────────────────────────────────────────────────

def refresh_state(force: bool = False) -> bool:
    """
    Récupère un nouveau batch et le merge dans l'état golden.
    Retourne True si le fetch a réussi.
    Respecte FETCH_INTERVAL_SECONDS pour éviter le flood.
    """
    global _last_fetch

    now = time.time()
    if not force and (now - _last_fetch) < FETCH_INTERVAL_SECONDS:
        return True   # Pas encore le moment, état déjà frais

    raw = _fetch_raw()
    if not raw:
        return False

    parsed = _parse_raw(raw)

    with _lock:
        _merge_into_state(parsed)
        _prune_old_entries()
        _last_fetch = time.time()

    return True


def get_stable_data() -> Dict:
    """
    Retourne un snapshot de l'état golden, utilisable comme remplacement
    drop-in de api.fetch() dans toutes les vues.

    Tente un refresh si les données sont périmées ; si le fetch échoue,
    retourne l'état précédent (dégradé mais stable).
    """
    refresh_state()   # No-op si fetch trop récent

    with _lock:
        # Construire les listes à partir de l'état golden
        terminals = []
        for terminal in _golden_state.values():
            t = dict(terminal)
            if t.get("_stale"):
                # Simuler un terminal offline
                t["Uptime"]        = 0
                t["SignalQuality"] = 0
            terminals.append(t)

        # Agréger les routeurs par DishId (garder le plus récent par clé)
        routers = list(_router_state.values())

        ip_allocs = list(_ip_state.values())

    return {
        "user_terminals": terminals,
        "routers":        routers,
        "ip_allocs":      ip_allocs,
        "metadata":       {
            "source":     "golden_state",
            "last_fetch": datetime.fromtimestamp(_last_fetch).isoformat() if _last_fetch else None,
            "terminals":  len(terminals),
            "routers":    len(routers),
        },
        "raw_timestamp": datetime.now().isoformat(),
    }


def get_state_info() -> Dict:
    """Méta-infos sur l'état du cache (utile pour un endpoint /health)."""
    now = time.time()
    stale_count = sum(1 for t in _golden_state.values() if t.get("_stale"))
    return {
        "total_terminals_cached": len(_golden_state),
        "stale_terminals":        stale_count,
        "total_routers_cached":   len(_router_state),
        "last_fetch_seconds_ago": round(now - _last_fetch, 1) if _last_fetch else None,
        "fetch_interval":         FETCH_INTERVAL_SECONDS,
        "offline_threshold":      OFFLINE_THRESHOLD_SECONDS,
    }


# ── Adaptateur StarlinkAPI ────────────────────────────────────────────────────
# Permet de remplacer StarlinkAPI().fetch() par un simple appel à get_stable_data()
# sans toucher aux vues existantes.

class StableStarlinkAPI:
    """
    Remplaçant drop-in de StarlinkAPI qui utilise get_stable_data()
    au lieu d'un fetch HTTP brut à chaque requête.

    Usage dans les vues :
        api = StableStarlinkAPI()          # au lieu de StarlinkAPI()
        data = api.fetch()                 # identique
        kits = api.get_kits()              # identique
        ...
    """

    def __init__(self):
        self._data: Optional[Dict] = None

    def fetch(self) -> Dict:
        self._data = get_stable_data()
        return self._data

    # --- les méthodes ci-dessous délèguent à views.py sans copier la logique ---

    def _ensure_data(self):
        if not self._data:
            self.fetch()

    def get_kits(self):
        from .views import get_all_kits_status   # import local pour éviter les cycles
        self._ensure_data()
        return get_all_kits_status(self._data)

    def get_online_kits(self):
        return [k for k in self.get_kits() if k["status"]["online"]]

    def get_offline_kits(self):
        return [k for k in self.get_kits() if not k["status"]["online"]]

    def get_clients(self):
        
        self._ensure_data()
        return get_clients_statistics(self._data)

    def get_obstructed_kits(self, threshold: float = 5):
        from .views import get_obstructed_kits
        self._ensure_data()
        return get_obstructed_kits(self._data, threshold)

    def get_misaligned_kits(self, threshold: float = 0.7):
        from .views import get_misaligned_kits
        self._ensure_data()
        return get_misaligned_kits(self._data, threshold)

    def get_kits_with_alerts(self):
        from .views import get_kits_with_alerts
        self._ensure_data()
        return get_kits_with_alerts(self._data)

    def get_report(self):
        from .views import generate_full_report
        self._ensure_data()
        return generate_full_report(self._data)

    def get_daily_report(self):
        from .views import generate_daily_report
        self._ensure_data()
        return generate_daily_report(self._data)

    def export_csv(self):
        from .views import export_to_csv
        self._ensure_data()
        return export_to_csv(self._data)

    def refresh(self):
        refresh_state(force=True)
        self._data = None
        self.fetch()