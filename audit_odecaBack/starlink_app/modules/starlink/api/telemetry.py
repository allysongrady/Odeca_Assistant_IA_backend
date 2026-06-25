import json
import time
import datetime as dt
from pathlib import Path

from ..starlink_sdk.client import StarlinkClient



# STREAM_PATH = "/public/v2/telemetry/stream"
STREAM_PATH = "/public/v2/telemetry/query"


# --------------------
# Helpers fichiers
# --------------------

def dump_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


def append_jsonl(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(obj, ensure_ascii=False) + "\n")


# --------------------
# Helpers parsing API
# --------------------

def extract_items(response: dict) -> list:
    if not isinstance(response, dict):
        return []

    content = response.get("content")

    if isinstance(content, dict):
        for k in ("results", "items", "data", "events", "telemetry"):
            v = content.get(k)
            if isinstance(v, list):
                return v

    if isinstance(content, list):
        return content

    for k in ("results", "items", "data", "events", "telemetry"):
        v = response.get(k)
        if isinstance(v, list):
            return v

    return []


def extract_cursor(response: dict):
    if not isinstance(response, dict):
        return None

    content = response.get("content")

    if isinstance(content, dict):
        for k in ("nextCursor", "cursor", "continuationToken", "nextToken"):
            if content.get(k):
                return content.get(k)

    for k in ("nextCursor", "cursor", "continuationToken", "nextToken"):
        if response.get(k):
            return response.get(k)

    return None


# --------------------
# Appel API Starlink
# --------------------



# def stream_once(batch_size: int = 1000, max_linger_ms: int = 15000) -> dict:
#     client = StarlinkClient()
#     payload = {
#         "batchSize": batch_size,
#         "maxLingerMs": max_linger_ms,
#     }
#     return client.post(STREAM_PATH, json=payload)

def stream_once(batch_size: int = 1000, max_linger_ms: int = 5000) -> dict:
    """
    Récupère les données de télémetry via l'API Starlink.
    Utilise /query pour des données STABLES (pas d'index de lecture).
    """
    client = StarlinkClient()
    payload = {
        "batchSize": batch_size,
        "maxLingerMs": max_linger_ms,
    }
    return client.post(STREAM_PATH, json=payload)


# --------------------
# Collecte contrôlée
# --------------------

def collect_batches(
    out_dir: str = "telemetry_out",
    batch_size: int = 50,
    sleep_s: float = 2.0,
    max_batches: int = 1,
) -> dict:
    """
    Collecte N batches de télémétrie.
    Retourne un résumé exploitable par l’API.
    """
    out = Path(out_dir)
    cursor = None
    total_items = 0

    for batch in range(max_batches):
        now = dt.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
        raw_path = out / "raw" / f"batch_{batch:06d}_{now}.json"
        items_path = out / "items.jsonl"

        response = stream_once(batch_size=batch_size, cursor=cursor)

        dump_json(raw_path, response)

        items = extract_items(response)
        for item in items:
            append_jsonl(items_path, item)

        total_items += len(items)

        new_cursor = extract_cursor(response)
        if new_cursor:
            cursor = new_cursor

        if batch < max_batches - 1:
            time.sleep(sleep_s)

    return {
        "batches": max_batches,
        "items_collected": total_items,
        "output_dir": str(out.resolve()),
        "last_cursor": cursor,
    }



#=================================================
def aggregate_router_metrics(event: dict) -> dict:
    clients = event.get("clients", [])
    wan = event.get("wan", {})

    def stats(values):
        if not values:
            return None, None, None
        return min(values), max(values), sum(values) / len(values)

    def filter_clients(iface):
        return [c for c in clients if c.get("interface") == iface]

    wifi_2 = filter_clients("WIFI_2GHZ")
    wifi_5 = filter_clients("WIFI_5GHZ")
    eth = filter_clients("ETHERNET")

    return {
        "Clients": len(clients),
        "Clients2Ghz": len(wifi_2),
        "Clients5Ghz": len(wifi_5),
        "ClientsEth": len(eth),

        "WanRxBytes": wan.get("rxBytes"),
        "WanTxBytes": wan.get("txBytes"),

        "Clients2GhzRxRateMbpsMin": stats([c.get("rxRateMbps") for c in wifi_2])[0],
        "Clients2GhzRxRateMbpsMax": stats([c.get("rxRateMbps") for c in wifi_2])[1],
        "Clients2GhzRxRateMbpsAvg": stats([c.get("rxRateMbps") for c in wifi_2])[2],

        "Clients5GhzRxRateMbpsMin": stats([c.get("rxRateMbps") for c in wifi_5])[0],
        "Clients5GhzRxRateMbpsMax": stats([c.get("rxRateMbps") for c in wifi_5])[1],
        "Clients5GhzRxRateMbpsAvg": stats([c.get("rxRateMbps") for c in wifi_5])[2],

        "Clients2GhzSignalStrengthMin": stats([c.get("signalStrength") for c in wifi_2])[0],
        "Clients2GhzSignalStrengthMax": stats([c.get("signalStrength") for c in wifi_2])[1],
        "Clients2GhzSignalStrengthAvg": stats([c.get("signalStrength") for c in wifi_2])[2],

        "Clients5GhzSignalStrengthMin": stats([c.get("signalStrength") for c in wifi_5])[0],
        "Clients5GhzSignalStrengthMax": stats([c.get("signalStrength") for c in wifi_5])[1],
        "Clients5GhzSignalStrengthAvg": stats([c.get("signalStrength") for c in wifi_5])[2],
    }
