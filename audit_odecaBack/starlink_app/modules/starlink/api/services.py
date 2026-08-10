from ..starlink_sdk.client import StarlinkClient

from ..starlink_sdk.endpoints import (
    account,
    data_usage,
    products,
    addresses,
    contacts,
    managed_customers,
    routers,
    service_lines,
    user_terminals,
    telemetry,
)


def get_account_info():
    client = StarlinkClient()
    return account.get_account(client)


def get_data_usage(previous=1, page=0, limit=50):
    client = StarlinkClient()
    return data_usage.query_data_usage(
        client,
        page=page,
        limit=limit,
        previous_billing_cycles=previous,
        service_line_numbers=[],
        active_only=True,
    )
    
def get_data_usage_new(previous, page, limit,sl,acc):
    client = StarlinkClient()
    return data_usage.query_data_usage(
        client,
        page=page,
        limit=limit,
        previous_billing_cycles=previous,
        service_line_numbers=[],
        active_only=True,
    )


def list_products(page=0, limit=50):
    client = StarlinkClient()
    return products.list_products(client, page=page, limit=limit)


def list_addresses(page=0, limit=50):
    client = StarlinkClient()
    return addresses.list_addresses(client, page=page, limit=limit)


def list_contacts(page=0, limit=50):
    client = StarlinkClient()
    return contacts.list_contacts(client, page=page, limit=limit)


def list_managed_customers(page=0, limit=50):
    client = StarlinkClient()
    return managed_customers.list_managed_customers(client, page=page, limit=limit)


def list_routers(page=0, limit=50):
    client = StarlinkClient()
    acc = account.get_account(client)
    account_number = acc["content"]["accountNumber"]
    return routers.list_routers(client, account_number, page, limit)


def get_router_config(config_id):
    client = StarlinkClient()
    return routers.get_router_config(client, config_id)


def list_service_lines(page, limit):
    client = StarlinkClient()
    return service_lines.list_service_lines(client, page, limit)


def get_service_line(service_line_number):
    client = StarlinkClient()
    return service_lines.get_service_line(client, service_line_number)


def list_user_terminals(page=0, limit=100, sl=None, status=None, ut=None):
    client = StarlinkClient()
    return user_terminals.list_user_terminals(
        client,
        page=page,
        limit=limit,
        service_line_numbers=sl,
        statuses=status,
        user_terminal_ids=ut,
    )


def stream_telemetry(batch_size=100, cursor=None):
    client = StarlinkClient()
    return telemetry.stream_telemetry(client, batch_size, cursor)
