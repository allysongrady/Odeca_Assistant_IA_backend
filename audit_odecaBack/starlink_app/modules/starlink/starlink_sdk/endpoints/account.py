from ..client import StarlinkClient

def get_account(client: StarlinkClient) -> dict:
    return client.get("/public/v2/account")
