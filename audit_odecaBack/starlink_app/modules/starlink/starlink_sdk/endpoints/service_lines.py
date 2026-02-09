from ..client import StarlinkClient

def list_service_lines(
    client: StarlinkClient,
    # page: int = 1,
    # limit: int = 100,
) -> dict:
    return client.get(
        "/public/v2/service-lines"
        # params={"page": page, "limit": limit},
    )

def get_service_line(
    client: StarlinkClient,
    service_line_number: str,
) -> dict:
    return client.get(f"/public/v2/service-lines/{service_line_number}")


def get_billing_partial_periods(
    client: StarlinkClient,
    service_line_number: str,
) -> dict:
    return client.get(
        f"/public/v2/service-lines/{service_line_number}/billing-cycles/partial-periods"
    )
