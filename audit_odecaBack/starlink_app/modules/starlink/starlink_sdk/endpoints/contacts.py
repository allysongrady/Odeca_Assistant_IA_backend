from ..client import StarlinkClient

def list_contacts(
    client: StarlinkClient,
    page: int = 0,
    limit: int = 50,
) -> dict:
    return client.get(
        "/public/v2/contacts",
        params={
            "page": page,
            "limit": limit, 
        },
    )
