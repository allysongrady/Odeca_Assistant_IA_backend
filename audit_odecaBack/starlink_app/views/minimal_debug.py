from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def minimal_debug_view(request):
    """
    Minimal debug view function
    """
    return JsonResponse({
        "status": "ok",
        "method": request.method,
        "path": request.path
    })


@csrf_exempt
def ultra_minimal_view(request):
    """
    Ultra minimal test view
    """
    return JsonResponse({"test": "ok"})
