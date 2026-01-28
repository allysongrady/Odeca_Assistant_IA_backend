"""
Version sécurisée de la vue usage qui gère les erreurs d'import
"""
from django.http import JsonResponse
from django.views import View
import sys
import traceback


class SafeStarlinkUsageView(View):
    """
    Version sécurisée de l'API Starlink Usage qui gère les erreurs d'import
    """
    
    def get(self, request):
        """
        Version sécurisée de l'endpoint usage
        """
        try:
            # Vérification des paramètres
            account_number = request.GET.get('acc')
            asset_number = request.GET.get('sl')
            
            if not account_number or not asset_number:
                return JsonResponse({
                    'success': False,
                    'error': 'Paramètres requis manquants',
                    'details': "Les paramètres 'acc' et 'sl' sont obligatoires"
                }, status=400)
            
            # Validation basique du format
            if not self._validate_formats(account_number, asset_number):
                return JsonResponse({
                    'success': False,
                    'error': 'Format de paramètre invalide',
                    'details': "Format des paramètres 'acc' ou 'sl' invalide"
                }, status=400)
            
            # Tentative d'import et d'utilisation du service
            try:
                # Import dynamique pour éviter les erreurs au niveau module
                from ..services.starlink_billing_service import StarlinkBillingService
                
                # Appel du service
                usage_data = StarlinkBillingService.get_usage_data(account_number, asset_number)
                
                if usage_data is None:
                    return JsonResponse({
                        'success': False,
                        'error': 'Erreur lors de la récupération des données',
                        'details': 'Impossible de récupérer les données depuis l\'API Starlink'
                    }, status=500)
                
                # Succès
                return JsonResponse({
                    'success': True,
                    'data': {
                        'account_number': account_number,
                        'asset_number': asset_number,
                        'usage_data': usage_data
                    }
                })
                
            except ImportError as e:
                return JsonResponse({
                    'success': False,
                    'error': 'Erreur de configuration du serveur',
                    'details': f'Module manquant: {str(e)}',
                    'debug_info': {
                        'python_version': sys.version,
                        'import_error': str(e),
                        'traceback': traceback.format_exc()
                    }
                }, status=500)
                
            except Exception as e:
                return JsonResponse({
                    'success': False,
                    'error': 'Erreur lors de l\'appel du service',
                    'details': str(e),
                    'debug_info': {
                        'exception_type': type(e).__name__,
                        'traceback': traceback.format_exc()
                    }
                }, status=500)
                
        except Exception as e:
            # Fallback absolu
            return JsonResponse({
                'success': False,
                'error': 'Erreur critique',
                'details': str(e),
                'debug_info': {
                    'python_version': sys.version,
                    'exception_type': type(e).__name__,
                    'traceback': traceback.format_exc()
                }
            }, status=500)
    
    def _validate_formats(self, account_number, asset_number):
        """
        Validation basique des formats sans dépendances externes
        """
        try:
            # Validation account_number (ACC-XXXXXXX-XXXXX-X)
            if not account_number or not account_number.startswith('ACC-'):
                return False
            
            acc_parts = account_number.split('-')
            if len(acc_parts) != 4:
                return False
            
            # Validation asset_number (SL-XX-XXXXXXX-XXXXX-XX)
            if not asset_number or not asset_number.startswith('SL-'):
                return False
            
            sl_parts = asset_number.split('-')
            if len(sl_parts) < 4:
                return False
            
            return True
            
        except Exception:
            return False