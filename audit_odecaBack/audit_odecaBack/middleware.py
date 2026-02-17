
import re


class NormalizePathMiddleware:
    """Réduit les slashes multiples au début du path à un seul slash."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        path = request.path
        if path.startswith("//"):
            # Remplacer un ou plusieurs slashes au début par un seul
            request.path = "/" + path.lstrip("/")
            # path_info est utilisé par le routing Django
            if hasattr(request, "path_info") and request.path_info.startswith("//"):
                request.path_info = "/" + request.path_info.lstrip("/")
        return self.get_response(request)
