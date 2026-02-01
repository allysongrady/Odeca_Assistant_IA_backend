from ..client import StarlinkClient

def list_managed_customers(
    client: StarlinkClient,
    page: int = 0,
    limit: int = 50,
) -> dict:
    return client.get(
        "/public/v2/managed/customers",
        params={
            "page": page,
            "limit": limit,
        },
    )
