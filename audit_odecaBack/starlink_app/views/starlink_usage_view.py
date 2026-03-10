from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.http import JsonResponse
import requests
import json
from django.conf import settings
from django.core.cache import cache
import logging

logger = logging.getLogger('starlink_app')


# def raise_for_status(self):
#         """Raises :class:`HTTPError`, if one occurred."""

#         http_error_msg = ""
#         if isinstance(self.reason, bytes):
#             # We attempt to decode utf-8 first because some servers
#             # choose to localize their reason strings. If the string
#             # isn't utf-8, we fall back to iso-8859-1 for all other
#             # encodings. (See PR #3538)
#             try:
#                 reason = self.reason.decode("utf-8")
#             except UnicodeDecodeError:
#                 reason = self.reason.decode("iso-8859-1")
#         else:
#             reason = self.reason

#         if 400 <= self.status_code < 500:
#             http_error_msg = (
#                 f"{self.status_code} Client Error: {reason} for url: {self.url}"
#             )

#         elif 500 <= self.status_code < 600:
#             http_error_msg = (
#                 f"{self.status_code} Server Error: {reason} for url: {self.url}"
#             )

#         if http_error_msg:
#             raise HTTPError(http_error_msg, response=self)


class StarlinkUsageAPIView(APIView):
    """
    API View proxy for Starlink usage statistics from external Starlink API
    """
    
    def get_starlink_token(self):
        """
        Obtenir un token d'authentification Starlink via OAuth2
        """
        # Vérifier si on a un token en cache
        try:
            cached_token = cache.get('starlink_access_token')
            if cached_token:
                logger.info("Token d'accès récupéré depuis le cache")
                return cached_token
        except Exception as cache_error:
            logger.warning(f"Erreur lors de la lecture du cache: {str(cache_error)}")
        
        try:
            # Configuration OAuth2 Starlink
            auth_url = getattr(settings, 'STARLINK_AUTH_URL', None)
            client_id = getattr(settings, 'STARLINK_CLIENT_ID', None)
            client_secret = getattr(settings, 'STARLINK_CLIENT_SECRET', None)
            
            # Vérifier que toutes les configurations sont présentes
            if not all([auth_url, client_id, client_secret]):
                logger.error("Configuration Starlink incomplète dans settings.py")
                logger.error(f"auth_url: {bool(auth_url)}, client_id: {bool(client_id)}, client_secret: {bool(client_secret)}")
                return None
            
            logger.info(f"Tentative d'authentification avec l'URL: {auth_url}")
            logger.info(f"Client ID: {client_id}")
            
            # Données pour l'authentification
            auth_data = {
                'grant_type': 'client_credentials',
                'client_id': client_id,
                'client_secret': client_secret
            }
            
            # Headers pour l'authentification
            auth_headers = {
                'Content-Type': 'application/x-www-form-urlencoded',
                'Accept': 'application/json'
            }
            
            # Faire la requête d'authentification
            logger.info("Envoi de la requête d'authentification...")
            auth_response = requests.post(
                auth_url,
                data=auth_data,
                headers=auth_headers,
                timeout=30
            )
            
            logger.info(f"Statut de la réponse d'authentification: {auth_response.status_code}")
            
            if auth_response.status_code == 200:
                token_data = auth_response.json()
                access_token = token_data.get('access_token')
                expires_in = token_data.get('expires_in', 3600)  # Par défaut 1 heure
                
                if access_token:
                    # Mettre en cache le token (avec une marge de sécurité de 5 minutes)
                    # S'assurer que le timeout est positif (minimum 60 secondes)
                    cache_timeout = max(60, expires_in - 300)
                    try:
                        cache.set('starlink_access_token', access_token, cache_timeout)
                        logger.info(f"Token Starlink obtenu avec succès (expire dans {cache_timeout}s)")
                    except Exception as cache_error:
                        logger.warning(f"Impossible de mettre le token en cache: {str(cache_error)}")
                    return access_token
                else:
                    logger.error("Token d'accès manquant dans la réponse")
                    logger.error(f"Réponse complète: {auth_response.text}")
                    return None
            else:
                logger.error(f"Erreur d'authentification Starlink: {auth_response.status_code}")
                logger.error(f"Réponse d'erreur complète: {auth_response.text}")
                try:
                    error_json = auth_response.json()
                    logger.error(f"Détails de l'erreur: {json.dumps(error_json, indent=2)}")
                except:
                    pass
                return None
                
        except requests.exceptions.Timeout:
            logger.error("Timeout lors de l'authentification Starlink")
            return None
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Erreur de connexion lors de l'authentification: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Erreur lors de l'obtention du token Starlink: {str(e)}")
            return None
    
    def make_starlink_request(self, url, headers, retry_on_401=True):
        """
        Faire une requête à l'API Starlink avec gestion automatique du renouvellement du token
        
        Args:
            url: URL de l'API à appeler
            headers: Headers de la requête (incluant Authorization)
            retry_on_401: Si True, réessaie automatiquement avec un nouveau token en cas de 401
            
        Returns:
            tuple: (response, success) où success indique si la requête a réussi
        """
        try:
            response = requests.get(url, headers=headers, timeout=30)
            
            # Si 401 et retry autorisé, tenter de renouveler le token
            if response.status_code == 401 and retry_on_401:
                logger.warning("Token expiré (401), tentative de renouvellement...")
                cache.delete('starlink_access_token')
                
                # Obtenir un nouveau token
                new_token = self.get_starlink_token()
                if new_token:
                    # Mettre à jour les headers avec le nouveau token
                    headers['Authorization'] = f'Bearer {new_token}'
                    # Réessayer UNE SEULE FOIS (retry_on_401=False pour éviter la boucle infinie)
                    return self.make_starlink_request(url, headers, retry_on_401=False)
                else:
                    logger.error("Impossible de renouveler le token")
                    return response, False
            
            return response, True
            
        except requests.exceptions.Timeout:
            logger.warning(f"Timeout pour l'URL {url}")
            return None, False
        except requests.exceptions.ConnectionError as e:
            logger.warning(f"Erreur de connexion pour l'URL {url}: {str(e)}")
            return None, False
        except Exception as e:
            logger.warning(f"Erreur pour l'URL {url}: {str(e)}")
            return None, False
        
        
    def get(self, request):
        """
        Get Starlink usage data from external Starlink API
        """
        try:
            # Récupérer les paramètres de la requête
            account = request.GET.get('acc')
            service_line = request.GET.get('sl')
            session = requests.Session()
            
            # Vérifier si les paramètres sont fournis
            if not account or not service_line:
                return Response({
                    "status": "error",
                    "message": "Les paramètres 'acc' et 'sl' sont requis"
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Obtenir le token d'authentification
            access_token = self.get_starlink_token()
            if not access_token:
                return Response({
                    "status": "error",
                    "message": "Impossible d'obtenir le token d'authentification Starlink"
                }, status=status.HTTP_401_UNAUTHORIZED)
            
            # Configuration de l'API Starlink
            api_base_url = settings.STARLINK_API_BASE
            #------------------------------------------------------------------------------
            #------------------------------------------------------------------------------
            r = session.post(
            settings.STARLINK_AUTH_URL,
            auth=(settings.STARLINK_CLIENT_ID, settings.STARLINK_CLIENT_SECRET),
            data={"grant_type": "client_credentials"},
            headers={
                "Accept": "application/json",
                "Content-Type": "application/x-www-form-urlencoded",
            },
            timeout=30,
        )
            # r.raise_for_status()
            data = r.json()

            _token = data["access_token"]

            #------------------------------------------------------------------------------
            #------------------------------------------------------------------------------
            #------------------------------------------------------------------------------
            
            # Headers pour l'API Starlink
            headers = {
                'Authorization': f'Bearer {_token}',
                'Content-Type': 'application/json',
                'Accept': 'application/json',
            }
            
            # Construire l'URL pour récupérer les données d'usage
            usage_urls = [
                f"{api_base_url}/{account}/service-line/{service_line}/usage",
                f"{api_base_url}/{account}/service-lines/{service_line}/usage",
                f"{api_base_url}/{account}/service-line/{service_line}/billing-cycle/current",
                f"{api_base_url}/{account}/service-lines/{service_line}/billing-cycle/current",
                f"{api_base_url}/{account}/service-line/{service_line}/billing-cycle/all",
                f"{api_base_url}/{account}/service-lines/{service_line}/billing-cycle/all",
            ]
            
            logger.info(f"Tentative de récupération des données d'usage pour acc={account}, sl={service_line}")

            # Essayer chaque URL jusqu'à ce qu'une fonctionne
            for i, usage_url in enumerate(usage_urls):
                logger.info(f"Essai {i+1}/6: {usage_url}")
                
                # Utiliser la méthode avec gestion automatique du renouvellement
                response, success = self.make_starlink_request(usage_url, headers)
                
                if not success or response is None:
                    continue
                
                logger.info(f"Réponse API Starlink (essai {i+1}): {response.status_code}")
                
                if response.status_code == 200:
                    # Succès ! Récupérer les données JSON
                    try:
                        starlink_data = response.json()
                    except ValueError as json_error:
                        logger.error(f"Erreur lors du décodage JSON: {str(json_error)}")
                        return Response({
                            "status": "error",
                            "message": "Erreur lors du traitement des données de l'API",
                            "details": str(json_error)
                        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

                    # Formater la réponse
                    usage_data = {
                        "status": "success",
                        "message": "Données d'usage Starlink récupérées avec succès",
                        "api_endpoint_used": usage_url,
                        "parameters": {
                            "account": account,
                            "service_line": service_line
                        },
                        "data": starlink_data
                    }

                    logger.info(f"Données récupérées avec succès via: {usage_url}")
                    return Response(usage_data, status=status.HTTP_200_OK)
                
                elif response.status_code == 404:
                    logger.info(f"404 pour l'URL {usage_url}, essai suivant...")
                    continue
                
                elif response.status_code == 401:
                    logger.error("Token expiré et impossible de le renouveler")
                    return Response({
                        "status": "error",
                        "message": "Token d'authentification expiré et impossible de le renouveler"
                    }, status=status.HTTP_401_UNAUTHORIZED)
                
                else:
                    logger.warning(f"Erreur {response.status_code} pour l'URL {usage_url}: {response.text[:200]}")
                    # Capture de l'erreur spécifique
                    return Response({
                        "status": "error",
                        "message": f"Erreur {response.status_code} lors de l'accès à l'API Starlink",
                        "details": response.text
                    }, status=response.status_code)

            # Aucune URL n'a fonctionné
            return Response({
                "status": "error",
                "message": "Aucune donnée d'usage trouvée pour les paramètres fournis",
                "details": "Toutes les URLs d'API ont été testées sans succès",
                "access_token": _token,
                "tested_urls": usage_urls,
                "parameters": {
                    "account": account,
                    "service_line": service_line
                }
            }, status=status.HTTP_404_NOT_FOUND)
            
        except Exception as e:
            logger.error(f"Erreur interne du serveur: {str(e)}")
            return Response({
                "status": "error",
                "message": f"Erreur interne du serveur: {str(e)}"
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)  
    
    # def get(self, request):
    #     """
    #     Get Starlink usage data from external Starlink API
    #     """
    #     try:
    #         # Récupérer les paramètres de la requête
    #         account = request.GET.get('acc')
    #         service_line = request.GET.get('sl')
            
    #         # Vérifier si les paramètres sont fournis
    #         if not account or not service_line:
    #             return Response({
    #                 "status": "error",
    #                 "message": "Les paramètres 'acc' et 'sl' sont requis"
    #             }, status=status.HTTP_400_BAD_REQUEST)
            
    #         # Obtenir le token d'authentification
    #         access_token = self.get_starlink_token()
    #         if not access_token:
    #             return Response({
    #                 "status": "error",
    #                 "message": "Impossible d'obtenir le token d'authentification Starlink"
    #             }, status=status.HTTP_401_UNAUTHORIZED)
            
    #         # Configuration de l'API Starlink
    #         api_base_url = settings.STARLINK_API_BASE
            
    #         # Headers pour l'API Starlink
    #         headers = {
    #             'Authorization': f'Bearer {access_token}',
    #             'Content-Type': 'application/json',
    #             'Accept': 'application/json',
    #         }
            
    #         # Construire l'URL pour récupérer les données d'usage
    #         # Essayer différents formats d'URL selon la documentation Starlink
    #         usage_urls = [
    #             f"{api_base_url}/{account}/service-line/{service_line}/usage",
    #             f"{api_base_url}/{account}/service-lines/{service_line}/usage",
    #             f"{api_base_url}/{account}/service-line/{service_line}/billing-cycle/current",
    #             f"{api_base_url}/{account}/service-lines/{service_line}/billing-cycle/current",
    #             f"{api_base_url}/{account}/service-line/{service_line}/billing-cycle/all",
    #             f"{api_base_url}/{account}/service-lines/{service_line}/billing-cycle/all",
    #         ]
            
    #         logger.info(f"Tentative de récupération des données d'usage pour acc={account}, sl={service_line}")
            
    #         # Essayer chaque URL jusqu'à ce qu'une fonctionne
    #         for i, usage_url in enumerate(usage_urls):
    #             logger.info(f"Essai {i+1}/6: {usage_url}")
                
    #             # Utiliser la méthode avec gestion automatique du renouvellement
    #             response, success = self.make_starlink_request(usage_url, headers)
                
    #             if not success or response is None:
    #                 continue
                
    #             logger.info(f"Réponse API Starlink (essai {i+1}): {response.status_code}")
                
    #             if response.status_code == 200:
    #                 # Succès ! Récupérer les données JSON
    #                 starlink_data = response.json()
                    
    #                 # Formater la réponse
    #                 usage_data = {
    #                     "status": "success",
    #                     "message": "Données d'usage Starlink récupérées avec succès",
    #                     "api_endpoint_used": usage_url,
    #                     "parameters": {
    #                         "account": account,
    #                         "service_line": service_line
    #                     },
    #                     "data": starlink_data
    #                 }
                    
    #                 logger.info(f"Données récupérées avec succès via: {usage_url}")
    #                 return Response(usage_data, status=status.HTTP_200_OK)
                
    #             elif response.status_code == 404:
    #                 logger.info(f"404 pour l'URL {usage_url}, essai suivant...")
    #                 continue
                
    #             elif response.status_code == 401:
    #                 # Si on arrive ici, c'est que le renouvellement a échoué
    #                 logger.error("Token expiré et impossible de le renouveler")
    #                 return Response({
    #                     "status": "error",
    #                     "message": "Token d'authentification expiré et impossible de le renouveler"
    #                 }, status=status.HTTP_401_UNAUTHORIZED)
                
    #             else:
    #                 logger.warning(f"Erreur {response.status_code} pour l'URL {usage_url}: {response.text[:200]}")
    #                 continue
            
    #         # Aucune URL n'a fonctionné
    #         return Response({
    #             "status": "error",
    #             "message": "Aucune donnée d'usage trouvée pour les paramètres fournis",
    #             "details": "Toutes les URLs d'API ont été testées sans succès",
    #             "tested_urls": usage_urls,
    #             "parameters": {
    #                 "account": account,
    #                 "service_line": service_line
    #             }
    #         }, status=status.HTTP_404_NOT_FOUND)
            
    #     except Exception as e:
    #         logger.error(f"Erreur interne du serveur: {str(e)}")
    #         return Response({
    #             "status": "error",
    #             "message": f"Erreur interne du serveur: {str(e)}"
    #         }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
