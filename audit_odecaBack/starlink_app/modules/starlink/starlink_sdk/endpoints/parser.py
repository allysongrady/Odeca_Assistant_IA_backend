from .h3_utils import h3_to_lat_lng

def enrich_telemetry_with_geo(data: dict) -> dict:
    """
    Ajoute latitude / longitude à chaque item telemetry si H3CellId existe
    """
    content = data.get("content")

    if not isinstance(content, dict):
        return data

    items = (
        content.get("results")
        or content.get("items")
        or content.get("telemetry")
        or []
    )

    if not isinstance(items, list):
        return data

    for item in items:
        h3_cell_id = item.get("H3CellId")
        if h3_cell_id:
            lat, lng = h3_to_lat_lng(h3_cell_id)
            item["latitude"] = lat
            item["longitude"] = lng

    return data
