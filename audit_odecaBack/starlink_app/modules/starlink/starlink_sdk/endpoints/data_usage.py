from ..client import StarlinkClient

def query_data_usage(
    client: StarlinkClient,
    page: int = 0,
    limit: int = 50,
    sl: str = None,
    ac: str = None,
    service_line_numbers=None,
    previous_billing_cycles: int = 1,
    active_only: bool = True,
) -> dict:
    payload = {
        "serviceLineNumbers": service_line_numbers or ["SL-4799321-33388-85"],
        "previousBillingCycles": previous_billing_cycles,
        "activeServiceLinesOnly": active_only,
    }
    path = f"/public/v2/data-usage/query?page={page}&limit={limit}"
    if sl:
        path += f"&sl={sl}"
    if ac:
        path += f"&ac={ac}"
    return client.post(path, json=payload)
