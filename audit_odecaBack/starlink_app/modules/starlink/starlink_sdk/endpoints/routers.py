from ..client import StarlinkClient

def list_router_configs(client: StarlinkClient) -> dict:
    return client.get("/public/v2/routers/configs")

def list_routers(client: StarlinkClient, account_number: str, page: int = 0, limit: int = 50) -> dict:
    # V1 (plus standard dans le swagger)
    return client.get(
        f"/public/v1/account/{account_number}/routers",
        params={"page": page, "limit": limit},
    )

def get_router_config(client: StarlinkClient, config_id: str) -> dict:
    return client.get(f"/public/v2/routers/configs/{config_id}")

def get_router_local_content(client: StarlinkClient) -> dict:
    return client.get("/public/v2/routers/local-content")

def list_sandbox_clients(
    client: StarlinkClient,
    page: int = 0,
    limit: int = 1000,
) -> dict:
    # Doc: paginé 1000 par page
    return client.get(
        "/public/v2/routers/sandbox/clients",
        params={"page": page, "limit": limit},
    )