"""
Vue de debug ultra-simple pour identifier les problèmes en production
"""
from django.http import JsonResponse
from django.views import View
import sys
import traceback


class SimpleDebugView(View):
    """
    Vue de debug minimaliste qui ne dépend que de Django de base
    """
    
    def get(self, request):
        """
        Retourne des informations de debug basiques
        """
        try:
            debug_info = {
                'status': 'ok',
                'message': 'Vue de debug accessible',
                'python_version': sys.version,
                'django_available': True,
                'request_path': request.path,
                'request_method': request.method,
            }
            
            # Test des imports de base
            try:
                import json
                debug_info['json_available'] = True
            except ImportError:
                debug_info['json_available'] = False
            
            try:
                import requests
                debug_info['requests_available'] = True
                debug_info['requests_version'] = getattr(requests, '__version__', 'unknown')
            except ImportError as e:
                debug_info['requests_available'] = False
                debug_info['requests_error'] = str(e)
            
            try:
                from rest_framework.views import APIView
                debug_info['drf_available'] = True
            except ImportError as e:
                debug_info['drf_available'] = False
                debug_info['drf_error'] = str(e)
            
            try:
                from django.core.cache import cache
                cache.set('debug_test', 'ok', 60)
                test_result = cache.get('debug_test')
                cache.delete('debug_test')
                debug_info['cache_available'] = test_result == 'ok'
            except Exception as e:
                debug_info['cache_available'] = False
                debug_info['cache_error'] = str(e)
            
            # Test des settings
            try:
                from django.conf import settings
                debug_info['debug_mode'] = getattr(settings, 'DEBUG', 'unknown')
                debug_info['starlink_auth_url'] = getattr(settings, 'STARLINK_AUTH_URL', 'not_set')[:50] + '...' if getattr(settings, 'STARLINK_AUTH_URL', None) else 'not_set'
                debug_info['starlink_client_id'] = 'set' if getattr(settings, 'STARLINK_CLIENT_ID', None) else 'not_set'
            except Exception as e:
                debug_info['settings_error'] = str(e)
            
            return JsonResponse(debug_info)
            
        except Exception as e:
            # En cas d'erreur, retourner le minimum d'informations
            error_info = {
                'status': 'error',
                'error': str(e),
                'traceback': traceback.format_exc(),
                'python_version': sys.version,
            }
            return JsonResponse(error_info, status=500)