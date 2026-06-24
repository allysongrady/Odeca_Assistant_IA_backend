# """
# starlink_cache.py
# -----------------
# Cache stable pour les données Starlink.

# Problème résolu : avec Django runserver ou Gunicorn multi-workers,
# les variables globales Python ne sont PAS partagées entre workers.
# Solution : tout l'état est persisté dans Django cache (Redis/Memcached).

# Si vous n'avez pas Redis, ajoutez dans settings.py :
#     CACHES = {
#         "default": {
#             "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
#         }
#     }
# Cela fonctionne en single-process (dev). Pour la prod multi-workers,
# utilisez Redis :
#     pip install django-redis
#     CACHES = {
#         "default": {
#             "BACKEND": "django_redis.cache.RedisCache",
#             "LOCATION": "redis://127.0.0.1:6379/1",
#         }
#     }
# """

# import time
# import logging
# import threading
# from datetime import datetime
# from typing import Dict, List, Optional

# import requests
# from django.core.cache import cache

# logger = logging.getLogger(__name__)

# # ── Tunables ─────────────────────────────────────────────────────────────────

# STARLINK_ENDPOINT         = "https://apps.mediabox.bi:8030/starlink/telemetry/stream_v2_001/"
# OFFLINE_THRESHOLD_SECONDS = 120    # Kit absent depuis 2 min → marqué offline
# CACHE_TTL_SECONDS         = 600    # TTL Django cache (10 min)
# FETCH_INTERVAL_SECONDS    = 15     # Intervalle minimum entre deux fetchs HTTP
# MAX_BATCH_SIZE            = 1000
# MAX_LINGER_MS             = 15000

# # Clés Django cache
# _KEY_TERMINALS   = "slk_terminals"    # Dict {device_id: terminal}
# _KEY_ROUTERS     = "slk_routers"      # Dict {dish_router_key: router}
# _KEY_IP          = "slk_ip"           # Dict {device_id: ip_alloc}
# _KEY_COLUMNS     = "slk_columns"      # Dict colonnes par type
# _KEY_LAST_FETCH  = "slk_last_fetch"   # float timestamp dernier fetch
# _KEY_FETCH_LOCK  = "slk_fetch_lock"   # verrou distribué (best-effort)

# # Verrou local pour éviter les fetchs simultanés dans le même worker
# _local_lock = threading.Lock()


# # ── Helpers cache ─────────────────────────────────────────────────────────────

# def _cget(key: str, default=None):
#     """Lit depuis Django cache, retourne default si absent."""
#     try:
#         val = cache.get(key)
#         return val if val is not None else default
#     except Exception as e:
#         logger.error("Cache GET error [%s]: %s", key, e)
#         return default


# def _cset(key: str, value, ttl: int = CACHE_TTL_SECONDS):
#     """Écrit dans Django cache."""
#     try:
#         cache.set(key, value, ttl)
#     except Exception as e:
#         logger.error("Cache SET error [%s]: %s", key, e)


# # ── Fetch brut ────────────────────────────────────────────────────────────────

# def _fetch_raw() -> Optional[Dict]:
#     """Appel HTTP vers le proxy Starlink."""
#     try:
#         resp = requests.post(
#             STARLINK_ENDPOINT,
#             json={"batchSize": MAX_BATCH_SIZE, "maxLingerMs": MAX_LINGER_MS},
#             timeout=35,
#         )
#         if resp.status_code == 200:
#             return resp.json()
#         logger.warning("Starlink HTTP %s: %s", resp.status_code, resp.text[:200])
#     except Exception as exc:
#         logger.error("Starlink fetch error: %s", exc)
#     return None


# # ── Parse ─────────────────────────────────────────────────────────────────────

# def _parse_raw(data: Dict) -> Dict:
#     """Transforme le payload brut en listes typées."""
#     if not data or "data" not in data:
#         return {"user_terminals": [], "routers": [], "ip_allocs": []}

#     values       = data["data"].get("values", [])
#     column_names = data["data"].get("columnNamesByDeviceType", {})

#     # Mémoriser les colonnes dans le cache
#     if column_names:
#         existing = _cget(_KEY_COLUMNS, {})
#         existing.update(column_names)
#         _cset(_KEY_COLUMNS, existing)

#     col = _cget(_KEY_COLUMNS, column_names)

#     result: Dict = {"user_terminals": [], "routers": [], "ip_allocs": []}

#     for row in values:
#         if not row:
#             continue
#         device_type = row[0]

#         if device_type == "u":
#             obj = {c: (row[i] if i < len(row) else None)
#                    for i, c in enumerate(col.get("u", []))}
#             result["user_terminals"].append(obj)

#         elif device_type == "r":
#             obj = {c: (row[i] if i < len(row) else None)
#                    for i, c in enumerate(col.get("r", []))}
#             result["routers"].append(obj)

#         elif device_type == "i":
#             obj = {c: (row[i] if i < len(row) else None)
#                    for i, c in enumerate(col.get("i", []))}
#             result["ip_allocs"].append(obj)

#     return result


# # ── Merge dans le cache ───────────────────────────────────────────────────────

# def _merge_into_cache(parsed: Dict) -> None:
#     """
#     Merge un batch parsé dans l'état persisté (Django cache).
#     Un enregistrement plus récent remplace l'ancien pour le même device.
#     """
#     now = time.time()

#     # ── Terminaux ──
#     terminals = _cget(_KEY_TERMINALS, {})
#     for terminal in parsed.get("user_terminals", []):
#         dev_id = terminal.get("DeviceId")
#         if not dev_id:
#             continue
#         ts          = terminal.get("UtcTimestampNs", 0) or 0
#         existing_ts = (terminals.get(dev_id) or {}).get("UtcTimestampNs", 0) or 0
#         if ts >= existing_ts:
#             terminal["_seen_at"] = now
#             terminals[dev_id]    = terminal
#     _cset(_KEY_TERMINALS, terminals)

#     # ── Routeurs ──
#     routers = _cget(_KEY_ROUTERS, {})
#     for router in parsed.get("routers", []):
#         dish_id   = router.get("DishId")
#         router_id = router.get("DeviceId")
#         if not dish_id or not router_id:
#             continue
#         key         = f"{dish_id}_{router_id}"
#         ts          = router.get("UtcTimestampNs", 0) or 0
#         existing_ts = (routers.get(key) or {}).get("UtcTimestampNs", 0) or 0
#         if ts >= existing_ts:
#             router["_seen_at"] = now
#             routers[key]       = router
#     _cset(_KEY_ROUTERS, routers)

#     # ── IP allocs ──
#     ip_state = _cget(_KEY_IP, {})
#     for ip in parsed.get("ip_allocs", []):
#         dev_id = (ip.get("DeviceId") or "").replace("ip-", "")
#         if dev_id:
#             ip["_seen_at"]  = now
#             ip_state[dev_id] = ip
#     _cset(_KEY_IP, ip_state)


# # ── Pruning ───────────────────────────────────────────────────────────────────

# def _prune_stale(terminals: Dict) -> Dict:
#     """
#     Marque les terminaux comme stale s'ils n'ont pas été vus depuis
#     OFFLINE_THRESHOLD_SECONDS. Ne les supprime pas (restent visibles offline).
#     """
#     cutoff = time.time() - OFFLINE_THRESHOLD_SECONDS
#     for terminal in terminals.values():
#         if terminal.get("_seen_at", 0) < cutoff:
#             terminal["_stale"] = True
#         else:
#             terminal.pop("_stale", None)
#     return terminals


# # ── API publique ──────────────────────────────────────────────────────────────

# def refresh_state(force: bool = False) -> bool:
#     """
#     Récupère un nouveau batch et le merge dans le cache Django.
#     Respecte FETCH_INTERVAL_SECONDS pour éviter le flood.
#     Retourne True si le fetch a réussi (ou n'était pas nécessaire).
#     """
#     last_fetch = _cget(_KEY_LAST_FETCH, 0.0)
#     now        = time.time()

#     if not force and (now - last_fetch) < FETCH_INTERVAL_SECONDS:
#         return True  # Données encore fraîches

#     # Verrou local (un seul fetch par worker simultanément)
#     if not _local_lock.acquire(blocking=False):
#         return True  # Un autre thread fetche déjà

#     try:
#         raw = _fetch_raw()
#         if not raw:
#             return False

#         parsed = _parse_raw(raw)
#         _merge_into_cache(parsed)

#         # Pruning + sauvegarde
#         terminals = _cget(_KEY_TERMINALS, {})
#         terminals = _prune_stale(terminals)
#         _cset(_KEY_TERMINALS, terminals)

#         _cset(_KEY_LAST_FETCH, time.time(), CACHE_TTL_SECONDS)
#         logger.info(
#             "Starlink cache refreshed: %d terminals, %d routers",
#             len(terminals),
#             len(_cget(_KEY_ROUTERS, {})),
#         )
#         return True

#     finally:
#         _local_lock.release()


# def get_stable_data() -> Dict:
#     """
#     Retourne un snapshot de l'état golden depuis Django cache.
#     Tente un refresh si les données sont périmées.
#     Si le fetch échoue, retourne le dernier état connu.
#     """
#     refresh_state()  # No-op si fetch trop récent

#     terminals_raw = _cget(_KEY_TERMINALS, {})
#     routers_raw   = _cget(_KEY_ROUTERS, {})
#     ip_raw        = _cget(_KEY_IP, {})

#     # Construire les listes en appliquant l'état stale
#     terminals = []
#     for terminal in terminals_raw.values():
#         t = dict(terminal)
#         if t.get("_stale"):
#             t["Uptime"]        = 0
#             t["SignalQuality"] = 0
#         terminals.append(t)

#     routers   = list(routers_raw.values())
#     ip_allocs = list(ip_raw.values())

#     last_fetch = _cget(_KEY_LAST_FETCH, 0.0)

#     return {
#         "user_terminals": terminals,
#         "routers":        routers,
#         "ip_allocs":      ip_allocs,
#         "metadata": {
#             "source":     "django_cache",
#             "last_fetch": datetime.fromtimestamp(last_fetch).isoformat() if last_fetch else None,
#             "terminals":  len(terminals),
#             "routers":    len(routers),
#         },
#         "raw_timestamp": datetime.now().isoformat(),
#     }


# def get_state_info() -> Dict:
#     """Méta-infos sur l'état du cache (utile pour /cache/health/)."""
#     terminals  = _cget(_KEY_TERMINALS, {})
#     routers    = _cget(_KEY_ROUTERS, {})
#     last_fetch = _cget(_KEY_LAST_FETCH, 0.0)
#     now        = time.time()

#     stale  = sum(1 for t in terminals.values() if t.get("_stale"))
#     online = sum(
#         1 for t in terminals.values()
#         if not t.get("_stale")
#         and (t.get("Uptime") or 0) > 0
#         and (t.get("SignalQuality") or 0) > 0
#     )

#     return {
#         "total_terminals_cached": len(terminals),
#         "online_terminals":       online,
#         "stale_terminals":        stale,
#         "total_routers_cached":   len(routers),
#         "last_fetch_seconds_ago": round(now - last_fetch, 1) if last_fetch else None,
#         "fetch_interval_seconds": FETCH_INTERVAL_SECONDS,
#         "offline_threshold_seconds": OFFLINE_THRESHOLD_SECONDS,
#         "cache_backend": str(cache.__class__.__name__),
#     }

