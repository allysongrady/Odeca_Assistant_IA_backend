from ..client import StarlinkClient

def stream_telemetry(client: StarlinkClient, batch_size: int = 100, cursor: str | None = None) -> dict:
    payload = {"batchSize": batch_size}
    if cursor:
        payload["cursor"] = cursor  # seulement si l'API te renvoie un cursor

    return client.post("/public/v2/telemetry/stream", json=payload)
