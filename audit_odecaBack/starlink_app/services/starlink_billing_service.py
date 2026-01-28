"""
Service pour récupérer les données de facturation Starlink
"""
import requests
import logging
from django.conf import settings
from typing import Optional, Dict, Any
from .starlink_auth_service import StarlinkAuthService

logger = logging.getLogger(__name__)


class StarlinkBillingService:
    """Service pour récupérer les données de facturation depuis l'API Starlink"""
    
    @classmethod
    def get_usage_data(cls, account_number: str, asset_number: str) -> Optional[Dict[str, Any]]:
        """
        Récupère les données d'utilisation pour un compte et une ligne de service donnés
        
        Args:
            account_number (str): Numéro de compte Starlink
            asset_number (str): Numéro de ligne de service
            
        Returns:
            dict: Données d'utilisation ou None en cas d'erreur
        """
        access_token = StarlinkAuthService.get_access_token()
        if not access_token:
            logger.error("Impossible d'obtenir un token d'accès")
            return None
        
        url = cls._build_api_url(account_number, asset_number)
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        try:
            logger.info(f"Appel API Starlink: {url}")
            
            response = requests.get(url, headers=headers, timeout=30)
            
            if response.status_code == 200:
                logger.info("Données d'utilisation récupérées avec succès")
                return response.json()
            elif response.status_code == 401:
                # Token expiré, on le supprime du cache et on réessaie une fois
                logger.warning("Token expiré, tentative de renouvellement")
                StarlinkAuthService.clear_cached_token()
                
                # Nouvelle tentative avec un nouveau token
                new_token = StarlinkAuthService.get_access_token()
                if new_token:
                    headers['Authorization'] = f'Bearer {new_token}'
                    response = requests.get(url, headers=headers, timeout=30)
                    
                    if response.status_code == 200:
                        logger.info("Données d'utilisation récupérées avec succès après renouvellement du token")
                        return response.json()
                
                logger.error("Échec de l'authentification même après renouvellement du token")
                return None
            else:
                logger.error(f"Erreur API Starlink: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Erreur de connexion à l'API Starlink: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Erreur inattendue lors de l'appel API: {str(e)}")
            return None
    
    @classmethod
    def _build_api_url(cls, account_number: str, asset_number: str) -> str:
        """
        Construit l'URL de l'API pour récupérer les données de facturation
        
        Args:
            account_number (str): Numéro de compte
            asset_number (str): Numéro de ligne de service
            
        Returns:
            str: URL complète de l'API
        """
        return (
            f"{settings.STARLINK_API_BASE}/{account_number}/"
            f"service-lines/{asset_number}/billing-cycle/all"
            f"?includeUnknownDataBin=false"
        )