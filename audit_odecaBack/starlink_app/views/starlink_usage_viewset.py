"""
ViewSet pour l'endpoint /api/starlink/usage (compatible avec DRF router)
"""
import logging
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.decorators import action
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from ..services.starlink_billing_service import StarlinkBillingService

logger = logging.getLogger(__name__)


class StarlinkUsageViewSet(viewsets.ViewSet):
    """
    ViewSet pour récupérer les données d'utilisation Starlink
    Compatible avec le router DRF pour apparaître dans la documentation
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
    @action(detail=False, methods=['get'], url_path='get-usage')
    def get_usage(self, request):
        """
        Récupère les données d'utilisation Starlink
        
        Query Parameters:
            acc (str): Numéro de compte Starlink
            sl (str): Numéro de ligne de service
        """
        try:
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
            
            # Validation du format des paramètres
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
            
        except Exception as e:
            logger.error(f"Erreur inattendue dans StarlinkUsageViewSet: {str(e)}")
            return Response({
                'success': False,
                'error': 'Erreur interne du serveur',
                'details': 'Une erreur inattendue s\'est produite'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def _validate_account_format(self, account_number: str) -> bool:
        """
        Valide le format du numéro de compte Starlink
        Format attendu: ACC-XXXXXXX-XXXXX-X
        """
        if not account_number:
            return False
        
        # Validation basique du format
        parts = account_number.split('-')
        return (
            len(parts) == 4 and
            parts[0] == 'ACC' and
            all(part.isdigit() for part in parts[1:])
        )
    
    def _validate_asset_format(self, asset_number: str) -> bool:
        """
        Valide le format du numéro de ligne de service Starlink
        Format attendu: SL-XX-XXXXXXX-XXXXX-XX
        """
        if not asset_number:
            return False
        
        # Validation basique du format
        parts = asset_number.split('-')
        return (
            len(parts) >= 4 and
            parts[0] == 'SL' and
            len(parts[1]) >= 1  # Au moins un caractère pour la partie après SL
        )
    
    def list(self, request):
        """
        Méthode list par défaut pour le ViewSet
        Redirige vers la documentation de l'endpoint
        """
        return Response({
    "message": "Starlink Usage Endpoint",
    "description": "Cet endpoint nécessite les paramètres acc et sl d’un kit pour retourner les données de consommation.",
    "documentation": "/api/docs/"
})
