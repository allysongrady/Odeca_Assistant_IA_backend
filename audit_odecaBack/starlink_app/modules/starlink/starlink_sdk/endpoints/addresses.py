from ..client import StarlinkClient

def list_addresses(
    client: StarlinkClient,
    page: int = 0,
    limit: int = 50,
    address_ids='c343999b-5447-4d3c-bfa2-0d624bddb2ab',
) -> dict:

    params = {
        "page": page,
        "limit": limit,
    }

    if address_ids:
        if isinstance(address_ids, str):
            address_ids = [address_ids]

        params["addressIds"] = ",".join(address_ids)

    return client.get("/public/v2/addresses", params=params)
