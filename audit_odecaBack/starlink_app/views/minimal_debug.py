"""
Vue de debug minimale utilisant une fonction Django de base
"""
from django.http import JsonResponse, HttpResponse
import sys
import traceback


def minimal_debug_view(request):
    """
    Vue de debug ultra-minimale
    """
    try:
        # Test basique
        info = {
            'status': 'working',
            'message': 'Vue minimale accessible',
            'python': sys.version.split()[0],
            'path': request.path,
        }
        
        # Test import requests
        try:
            import requests
            info['requests'] = 'ok'
        except ImportError:
            info['requests'] = 'missing'
        
        # Test import rest_framework
        try:
            import rest_framework
            info['drf'] = 'ok'
        except ImportError:
            info['drf'] = 'missing'
        
        # Test settings
        try:
            from django.conf import settings
            info['debug'] = getattr(settings, 'DEBUG', 'unknown')
            info['starlink_config'] = 'ok' if hasattr(settings, 'STARLINK_AUTH_URL') else 'missing'
        except Exception:
            info['settings'] = 'error'
        
        return JsonResponse(info)
        
    except Exception as e:
        # Fallback absolu
        return HttpResponse(
            f"ERROR: {str(e)}\n\nTraceback:\n{traceback.format_exc()}",
            content_type="text/plain",
            status=500
        )


def ultra_minimal_view(request):
    """
    Vue ultra-minimale qui ne peut pas échouer
    """
    return HttpResponse("OK - Django fonctionne", content_type="text/plain")