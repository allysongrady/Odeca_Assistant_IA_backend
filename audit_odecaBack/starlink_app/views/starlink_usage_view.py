"""
Vue pour l'endpoint /api/starlink/usage
"""
import logging
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from ..services.starlink_billing_service import StarlinkBillingService
from django.conf import settings
import traceback

logger = logging.getLogger(__name__)


class StarlinkUsageAPIView(APIView):
    """
    API pour récupérer les données d'utilisation Starlink
    """
    permission_classes = [AllowAny]
    
    @extend_schema(
        summary="Récupérer les données d'utilisation Starlink",
        description="""
        Récupère les données de facturation et d'utilisation pour un compte Starlink spécifique.
        
        Paramètres requis:
        - acc: Numéro de compte Starlink (ex: ACC-5232391-32644-9)
        - sl: Numéro de ligne de service (ex: SL-DF-6891068-89947-83)
        """,
        parameters=[
            OpenApiParameter(
                name='acc',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                required=True,
                description='Numéro de compte Starlink'
            ),
            OpenApiParameter(
                name='sl',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                required=True,
                description='Numéro de ligne de service Starlink'
            ),
        ],
        responses={
            200: {
                "description": "Données d'utilisation récupérées avec succès",
                "example": {
                    "success": True,
                    "data": {
                        "account_number": "ACC-5232391-32644-9",
                        "asset_number": "SL-DF-6891068-89947-83",
                        "billing_cycles": []
                    }
                }
            },
            400: {
                "description": "Paramètres manquants",
                "example": {
                    "success": False,
                    "error": "Paramètres requis manquants",
                    "details": "Les paramètres 'acc' et 'sl' sont obligatoires"
                }
            },
            500: {
                "description": "Erreur serveur",
                "example": {
                    "success": False,
                    "error": "Erreur lors de la récupération des données",
                    "details": "Impossible de contacter l'API Starlink"
                }
            }
        },
        tags=['Starlink Usage']
    )
    def get(self, request):
        """
        Récupère les données d'utilisation Starlink
        
        Query Parameters:
            acc (str): Numéro de compte Starlink
            sl (str): Numéro de ligne de service
        """
        try:
            # Log de la requête entrante
            logger.info(f"Nouvelle requête Starlink Usage: {request.get_full_path()}")
            
            # Vérification de la configuration avant traitement
            config_check = self._check_configuration()
            if not config_check['valid']:
                logger.error(f"Configuration invalide: {config_check['errors']}")
                return Response({
                    'success': False,
                    'error': 'Configuration du serveur invalide',
                    'details': 'La configuration Starlink est incomplète',
                    'debug_info': config_check['errors'] if getattr(settings, 'DEBUG', False) else None
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
            # Validation des paramètres
            account_number = request.query_params.get('acc')
            asset_number = request.query_params.get('sl')
            
            if not account_number or not asset_number:
                logger.warning(f"Paramètres manquants - acc: {account_number}, sl: {asset_number}")
                return Response({
                    'success': False,
                    'error': 'Paramètres requis manquants',
                    'details': "Les paramètres 'acc' et 'sl' sont obligatoires"
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Validation du format des paramètres (optionnel mais recommandé)
            if not self._validate_account_format(account_number):
                logger.warning(f"Format de compte invalide: {account_number}")
                return Response({
                    'success': False,
                    'error': 'Format de paramètre invalide',
                    'details': "Le format du numéro de compte 'acc' est invalide"
                }, status=status.HTTP_400_BAD_REQUEST)
            
            if not self._validate_asset_format(asset_number):
                logger.warning(f"Format d'asset invalide: {asset_number}")
                return Response({
                    'success': False,
                    'error': 'Format de paramètre invalide',
                    'details': "Le format du numéro de ligne de service 'sl' est invalide"
                }, status=status.HTTP_400_BAD_REQUEST)
            
            logger.info(f"Récupération des données d'utilisation pour acc={account_number}, sl={asset_number}")
            
            # Appel du service pour récupérer les données
            usage_data = StarlinkBillingService.get_usage_data(account_number, asset_number)
            
            if usage_data is None:
                logger.error(f"Échec de récupération des données pour acc={account_number}, sl={asset_number}")
                return Response({
                    'success': False,
                    'error': 'Erreur lors de la récupération des données',
                    'details': 'Impossible de récupérer les données depuis l\'API Starlink'
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
            # Réponse de succès
            response_data = {
                'success': True,
                'data': {
                    'account_number': account_number,
                    'asset_number': asset_number,
                    'usage_data': usage_data
                }
            }
            
            logger.info(f"Données d'utilisation récupérées avec succès pour acc={account_number}, sl={asset_number}")
            return Response(response_data, status=status.HTTP_200_OK)
            
        except ImportError as e:
            logger.error(f"Erreur d'import dans StarlinkUsageAPIView: {str(e)}")
            return Response({
                'success': False,
                'error': 'Erreur de configuration du serveur',
                'details': 'Module manquant ou mal configuré',
                'debug_info': str(e) if getattr(settings, 'DEBUG', False) else None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
            
        except Exception as e:
            logger.error(f"Erreur inattendue dans StarlinkUsageAPIView: {str(e)}")
            logger.error(f"Traceback: {traceback.format_exc()}")
            return Response({
                'success': False,
                'error': 'Erreur interne du serveur',
                'details': 'Une erreur inattendue s\'est produite',
                'debug_info': str(e) if getattr(settings, 'DEBUG', False) else None
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def _check_configuration(self):
        """Vérification de la configuration Starlink"""
        try:
            required_settings = [
                'STARLINK_AUTH_URL',
                'STARLINK_API_BASE',
                'STARLINK_CLIENT_ID',
                'STARLINK_CLIENT_SECRET'
            ]
            
            errors = []
            
            for setting in required_settings:
                if not hasattr(settings, setting):
                    errors.append(f"{setting} non défini")
                elif not getattr(settings, setting):
                    errors.append(f"{setting} vide")
            
            return {
                'valid': len(errors) == 0,
                'errors': errors
            }
            
        except Exception as e:
            return {
                'valid': False,
                'errors': [f"Erreur lors de la vérification: {str(e)}"]
            }
    
    def _validate_account_format(self, account_number: str) -> bool:
        """
        Valide le format du numéro de compte Starlink
        Format attendu: ACC-XXXXXXX-XXXXX-X
        """
        try:
            if not account_number:
                return False
            
            # Validation basique du format
            parts = account_number.split('-')
            return (
                len(parts) == 4 and
                parts[0] == 'ACC' and
                all(part.isdigit() for part in parts[1:])
            )
        except Exception:
            return False
    
    def _validate_asset_format(self, asset_number: str) -> bool:
        """
        Valide le format du numéro de ligne de service Starlink
        Format attendu: SL-XX-XXXXXXX-XXXXX-XX
        """
        try:
            if not asset_number:
                return False
            
            # Validation basique du format
            parts = asset_number.split('-')
            return (
                len(parts) >= 4 and
                parts[0] == 'SL' and
                len(parts[1]) >= 1  # Au moins un caractère pour la partie après SL
            )
        except Exception:
            return False