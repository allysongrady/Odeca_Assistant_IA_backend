"""
Service d'authentification Starlink OAuth2
"""
import requests
import logging
from django.conf import settings
from django.core.cache import cache
from typing import Optional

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
        # Vérifier le cache d'abord
        cached_token = cache.get(cls.CACHE_KEY)
        if cached_token:
            logger.info("Token d'accès récupéré depuis le cache")
            return cached_token
        
        # Obtenir un nouveau token
        token = cls._request_new_token()
        if token:
            # Mettre en cache le token (durée réduite pour sécurité)
            cache.set(cls.CACHE_KEY, token, cls.CACHE_TIMEOUT - 300)  # 55 minutes
            logger.info("Nouveau token d'accès obtenu et mis en cache")
        
        return token
    
    @classmethod
    def _request_new_token(cls) -> Optional[str]:
        """
        Demande un nouveau token d'accès à l'API Starlink
        
        Returns:
            str: Token d'accès ou None en cas d'erreur
        """
        try:
            headers = {
                'Content-Type': 'application/x-www-form-urlencoded'
            }
            
            data = {
                'grant_type': 'client_credentials',
                'client_id': settings.STARLINK_CLIENT_ID,
                'client_secret': settings.STARLINK_CLIENT_SECRET
            }
            
            logger.info(f"Demande de token à {settings.STARLINK_AUTH_URL}")
            
            response = requests.post(
                settings.STARLINK_AUTH_URL,
                headers=headers,
                data=data,
                timeout=30
            )
            
            if response.status_code == 200:
                token_data = response.json()
                access_token = token_data.get('access_token')
                
                if access_token:
                    logger.info("Token d'accès obtenu avec succès")
                    return access_token
                else:
                    logger.error("Token d'accès manquant dans la réponse")
                    return None
            else:
                logger.error(f"Erreur lors de l'authentification: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Erreur de connexion lors de l'authentification: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Erreur inattendue lors de l'authentification: {str(e)}")
            return None
    
    @classmethod
    def clear_cached_token(cls):
        """Supprime le token mis en cache (utile en cas d'erreur 401)"""
        cache.delete(cls.CACHE_KEY)
        logger.info("Token mis en cache supprimé")