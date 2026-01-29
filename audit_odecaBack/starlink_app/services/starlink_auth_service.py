"""
Service d'authentification Starlink OAuth2
"""
import requests
import logging
from django.conf import settings
from django.core.cache import cache
from typing import Optional
import json

logger = logging.getLogger(__name__)


class StarlinkAuthService:
    """Service pour gérer l'authentification OAuth2 avec l'API Starlink"""
    
    CACHE_KEY = "starlink_access_token"
    CACHE_TIMEOUT = 3600  # 1 heure
    
    @classmethod
    def get_access_token(cls) -> Optional[str]:
        """
        Récupère un token d'accès valide pour l'API Starlink.
        Utilise le cache pour éviter les appels répétés.
        
        Returns:
            str: Token d'accès ou None en cas d'erreur
        """
        try:
            # Vérifier le cache d'abord
            cached_token = cache.get(cls.CACHE_KEY)
            if cached_token:
                logger.info("Token d'accès récupéré depuis le cache")
                return cached_token
        except Exception as e:
            logger.warning(f"Erreur lors de la récupération du cache: {e}")
        
        # Obtenir un nouveau token
        token = cls._request_new_token()
        if token:
            try:
                # Mettre en cache le token (durée réduite pour sécurité)
                cache.set(cls.CACHE_KEY, token, cls.CACHE_TIMEOUT - 300)  # 55 minutes
                logger.info("Nouveau token d'accès obtenu et mis en cache")
            except Exception as e:
                logger.warning(f"Erreur lors de la mise en cache: {e}")
        
        return token
    
    @classmethod
    def _request_new_token(cls) -> Optional[str]:
        """
        Demande un nouveau token d'accès à l'API Starlink
        
        Returns:
            str: Token d'accès ou None en cas d'erreur
        """
        try:
            # Vérification des paramètres de configuration
            auth_url = getattr(settings, 'STARLINK_AUTH_URL', None)
            client_id = getattr(settings, 'STARLINK_CLIENT_ID', None)
            client_secret = getattr(settings, 'STARLINK_CLIENT_SECRET', None)
            
            if not all([auth_url, client_id, client_secret]):
                logger.error("Configuration Starlink incomplète")
                return None
            
            headers = {
                'Content-Type': 'application/x-www-form-urlencoded',
                'User-Agent': 'Django-Starlink-Client/1.0'
            }
            
            data = {
                'grant_type': 'client_credentials',
                'client_id': client_id,
                'client_secret': client_secret
            }
            
            logger.info(f"Demande de token à {auth_url}")
            
            response = requests.post(
                auth_url,
                headers=headers,
                data=data,
                timeout=30,
                verify=True  # Vérification SSL
            )
            
            logger.info(f"Réponse de l'API d'authentification: {response.status_code}")
            
            if response.status_code == 200:
                try:
                    token_data = response.json()
                    access_token = token_data.get('access_token')
                    
                    if access_token:
                        logger.info("Token d'accès obtenu avec succès")
                        return access_token
                    else:
                        logger.error("Token d'accès manquant dans la réponse")
                        logger.debug(f"Réponse complète: {json.dumps(token_data, indent=2)}")
                        return None
                except json.JSONDecodeError as e:
                    logger.error(f"Erreur de décodage JSON: {e}")
                    logger.debug(f"Contenu de la réponse: {response.text[:500]}")
                    return None
            else:
                logger.error(f"Erreur lors de l'authentification: {response.status_code}")
                logger.debug(f"Réponse: {response.text[:500]}")
                return None
                
        except requests.exceptions.SSLError as e:
            logger.error(f"Erreur SSL lors de l'authentification: {str(e)}")
            return None
        except requests.exceptions.Timeout as e:
            logger.error(f"Timeout lors de l'authentification: {str(e)}")
            return None
        except requests.exceptions.ConnectionError as e:
            logger.error(f"Erreur de connexion lors de l'authentification: {str(e)}")
            return None
        except requests.exceptions.RequestException as e:
            logger.error(f"Erreur de requête lors de l'authentification: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Erreur inattendue lors de l'authentification: {str(e)}")
            return None
    
    @classmethod
    def clear_cached_token(cls):
        """Supprime le token mis en cache (utile en cas d'erreur 401)"""
        try:
            cache.delete(cls.CACHE_KEY)
            logger.info("Token mis en cache supprimé")
        except Exception as e:
            logger.warning(f"Erreur lors de la suppression du cache: {e}")
    
    @classmethod
    def health_check(cls) -> dict:
        """
        Vérification de santé du service d'authentification
        
        Returns:
            dict: Statut de santé
        """
        try:
            # Vérifier la configuration
            auth_url = getattr(settings, 'STARLINK_AUTH_URL', None)
            client_id = getattr(settings, 'STARLINK_CLIENT_ID', None)
            client_secret = getattr(settings, 'STARLINK_CLIENT_SECRET', None)
            
            config_ok = all([auth_url, client_id, client_secret])
            
            # Vérifier le cache
            cache_ok = True
            try:
                cache.set('health_check', 'ok', 60)
                cache_ok = cache.get('health_check') == 'ok'
                cache.delete('health_check')
            except Exception:
                cache_ok = False
            
            # Vérifier la connectivité réseau (optionnel)
            network_ok = True
            try:
                if auth_url:
                    response = requests.head(auth_url, timeout=5)
                    network_ok = response.status_code < 500
            except Exception:
                network_ok = False
            
            return {
                'status': 'healthy' if all([config_ok, cache_ok]) else 'unhealthy',
                'configuration': config_ok,
                'cache': cache_ok,
                'network': network_ok,
                'timestamp': logger.handlers[0].formatter.formatTime(logger.makeRecord('', 0, '', 0, '', (), None)) if logger.handlers else 'unknown'
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e),
                'timestamp': 'unknown'
            }