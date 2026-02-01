from ..client import StarlinkClient

def list_products(
    client: StarlinkClient,
    page: int = 0,
    limit: int = 50,
) -> dict:
    return client.get(
        "/public/v2/products",
        params={
            "page": page,
            "limit": limit,
        },
    )
