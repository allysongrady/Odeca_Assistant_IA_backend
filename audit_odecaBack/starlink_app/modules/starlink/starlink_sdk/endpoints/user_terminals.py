from ..client import StarlinkClient

def list_user_terminals(
    client: StarlinkClient,
    page: int = 0,
    limit: int = 100,
    # filtres optionnels (selon ce que ton tenant supporte)
    service_line_numbers=None,
    statuses=None,
    user_terminal_ids=None,
) -> dict:
    params = {"page": page, "limit": limit}

    # Helpers: accepter str ou list
    def _as_csv(x):
        if x is None:
            return None
        if isinstance(x, str):
            return x
        if isinstance(x, (list, tuple, set)):
            return ",".join([str(i) for i in x])
        return str(x)

    v = _as_csv(service_line_numbers)
    if v:
        params["serviceLineNumbers"] = v

    v = _as_csv(statuses)
    if v:
        params["statuses"] = v

    v = _as_csv(user_terminal_ids)
    if v:
        params["userTerminalIds"] = v

    return client.get("/public/v2/user-terminals", params=params)
