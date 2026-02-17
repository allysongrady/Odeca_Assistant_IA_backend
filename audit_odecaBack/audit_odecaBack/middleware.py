"""
Normalise le path des requêtes (évite 404 sur //module_route/... ou DELETE).
"""


class NormalizePathMiddleware:
    """Réduit les slashes multiples au début du path pour que le routage Django matche."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Modifier PATH_INFO dans l'environ (request.path/path_info en dépendent)
        path_info = request.environ.get("PATH_INFO", "/")
        if path_info.startswith("//"):
            request.environ["PATH_INFO"] = "/" + path_info.lstrip("/")
        return self.get_response(request)
