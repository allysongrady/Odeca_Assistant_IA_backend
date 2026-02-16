from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
import requests
from django.conf import settings
from django.core.cache import cache
import logging

logger = logging.getLogger('starlink_app')


class TestStarlinkAuthView(APIView):
    """
    Endpoint de test pour diagnostiquer l'authentification Starlink
    """
    
    def get(self, request):
        """
        Tester l'authentification Starlink et retourner les détails
        """
        try:
            # Vérifier la configuration
            config_check = {
                "auth_url": settings.STARLINK_AUTH_URL,
                "api_base": settings.STARLINK_API_BASE,
                "client_id": settings.STARLINK_CLIENT_ID,
                "client_secret_configured": bool(settings.STARLINK_CLIENT_SECRET),
                "client_secret_length": len(settings.STARLINK_CLIENT_SECRET) if settings.STARLINK_CLIENT_SECRET else 0
            }
            
            # Vérifier le cache
            cached_token = cache.get('starlink_access_token')
            cache_status = {
                "has_cached_token": bool(cached_token),
                "cached_token_preview": f"{cached_token[:20]}..." if cached_token else None
            }
            
            # Tenter l'authentification
            auth_url = settings.STARLINK_AUTH_URL
            client_id = settings.STARLINK_CLIENT_ID
            client_secret = settings.STARLINK_CLIENT_SECRET
            
            auth_data = {
                'grant_type': 'client_credentials',
                'client_id': client_id,
                'client_secret': client_secret
            }
            
            auth_headers = {
                'Content-Type': 'application/x-www-form-urlencoded',
                'Accept': 'application/json'
            }
            
            logger.info(f"Test d'authentification vers: {auth_url}")
            
            auth_response = requests.post(
                auth_url,
                data=auth_data,
                headers=auth_headers,
                timeout=30
            )
            
            auth_result = {
                "status_code": auth_response.status_code,
                "headers": dict(auth_response.headers),
                "response_preview": auth_response.text[:500] if auth_response.text else None
            }
            
            # Essayer de parser la réponse JSON
            try:
                response_json = auth_response.json()
                auth_result["response_json"] = response_json
                
                if auth_response.status_code == 200:
                    auth_result["success"] = True
                    auth_result["has_access_token"] = "access_token" in response_json
                    auth_result["token_type"] = response_json.get("token_type")
                    auth_result["expires_in"] = response_json.get("expires_in")
                else:
                    auth_result["success"] = False
                    auth_result["error"] = response_json.get("error")
                    auth_result["error_description"] = response_json.get("error_description")
            except Exception as json_error:
                auth_result["json_parse_error"] = str(json_error)
            
            return Response({
                "status": "test_completed",
                "config": config_check,
                "cache": cache_status,
                "authentication_test": auth_result
            }, status=status.HTTP_200_OK)
            
        except requests.exceptions.Timeout:
            return Response({
                "status": "error",
                "message": "Timeout lors de la connexion à l'API Starlink",
                "config": config_check
            }, status=status.HTTP_504_GATEWAY_TIMEOUT)
            
        except requests.exceptions.ConnectionError as e:
            return Response({
                "status": "error",
                "message": f"Erreur de connexion: {str(e)}",
                "config": config_check
            }, status=status.HTTP_503_SERVICE_UNAVAILABLE)
            
        except Exception as e:
            logger.error(f"Erreur lors du test d'authentification: {str(e)}")
            return Response({
                "status": "error",
                "message": f"Erreur interne: {str(e)}",
                "config": config_check if 'config_check' in locals() else None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
