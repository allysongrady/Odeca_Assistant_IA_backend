"""
Vue de diagnostic pour l'API Starlink
"""
import logging
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.conf import settings
from ..services.starlink_auth_service import StarlinkAuthService
import sys
import os

logger = logging.getLogger(__name__)


class StarlinkHealthCheckView(APIView):
    """
    Vue de diagnostic pour vérifier l'état de l'API Starlink
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        """
        Retourne l'état de santé de l'API Starlink
        """
        try:
            # Informations système
            system_info = {
                'python_version': sys.version,
                'django_version': getattr(settings, 'DJANGO_VERSION', 'unknown'),
                'debug_mode': getattr(settings, 'DEBUG', False),
                'environment': 'production' if not getattr(settings, 'DEBUG', False) else 'development'
            }
            
            # Vérification de la configuration
            config_check = self._check_configuration()
            
            # Vérification du service d'authentification
            auth_health = StarlinkAuthService.health_check()
            
            # Vérification des dépendances
            dependencies_check = self._check_dependencies()
            
            # Vérification des permissions de fichiers
            file_permissions = self._check_file_permissions()
            
            # Statut global
            all_checks = [
                config_check['status'] == 'ok',
                auth_health['status'] in ['healthy', 'warning'],
                dependencies_check['status'] == 'ok',
                file_permissions['status'] == 'ok'
            ]
            
            overall_status = 'healthy' if all(all_checks) else 'unhealthy'
            
            response_data = {
                'status': overall_status,
                'timestamp': logger.handlers[0].formatter.formatTime(logger.makeRecord('', 0, '', 0, '', (), None)) if logger.handlers else 'unknown',
                'system': system_info,
                'configuration': config_check,
                'authentication': auth_health,
                'dependencies': dependencies_check,
                'file_permissions': file_permissions
            }
            
            return Response(response_data, status=status.HTTP_200_OK)
            
        except Exception as e:
            logger.error(f"Erreur dans health check: {str(e)}")
            return Response({
                'status': 'error',
                'error': str(e),
                'timestamp': 'unknown'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def _check_configuration(self):
        """Vérification de la configuration"""
        try:
            required_settings = [
                'STARLINK_AUTH_URL',
                'STARLINK_API_BASE',
                'STARLINK_CLIENT_ID',
                'STARLINK_CLIENT_SECRET'
            ]
            
            missing_settings = []
            empty_settings = []
            
            for setting in required_settings:
                if not hasattr(settings, setting):
                    missing_settings.append(setting)
                elif not getattr(settings, setting):
                    empty_settings.append(setting)
            
            if missing_settings or empty_settings:
                return {
                    'status': 'error',
                    'missing': missing_settings,
                    'empty': empty_settings
                }
            
            return {
                'status': 'ok',
                'message': 'Toutes les configurations sont présentes'
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }
    
    def _check_dependencies(self):
        """Vérification des dépendances Python"""
        try:
            dependencies = []
            
            # Test requests
            try:
                import requests
                dependencies.append({
                    'name': 'requests',
                    'version': requests.__version__,
                    'status': 'ok'
                })
            except ImportError as e:
                dependencies.append({
                    'name': 'requests',
                    'status': 'error',
                    'error': str(e)
                })
            
            # Test Django cache
            try:
                from django.core.cache import cache
                cache.set('health_test', 'ok', 60)
                test_result = cache.get('health_test')
                cache.delete('health_test')
                
                dependencies.append({
                    'name': 'django_cache',
                    'status': 'ok' if test_result == 'ok' else 'error',
                    'message': 'Cache fonctionnel' if test_result == 'ok' else 'Cache dysfonctionnel'
                })
            except Exception as e:
                dependencies.append({
                    'name': 'django_cache',
                    'status': 'error',
                    'error': str(e)
                })
            
            # Test DRF
            try:
                from rest_framework.views import APIView
                dependencies.append({
                    'name': 'django_rest_framework',
                    'status': 'ok'
                })
            except ImportError as e:
                dependencies.append({
                    'name': 'django_rest_framework',
                    'status': 'error',
                    'error': str(e)
                })
            
            # Statut global des dépendances
            all_deps_ok = all(dep['status'] == 'ok' for dep in dependencies)
            
            return {
                'status': 'ok' if all_deps_ok else 'error',
                'dependencies': dependencies
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }
    
    def _check_file_permissions(self):
        """Vérification des permissions de fichiers"""
        try:
            checks = []
            
            # Vérifier le dossier logs
            logs_dir = getattr(settings, 'BASE_DIR', '.') / 'logs'
            
            if os.path.exists(logs_dir):
                # Test d'écriture
                try:
                    test_file = logs_dir / 'health_check.tmp'
                    with open(test_file, 'w') as f:
                        f.write('test')
                    os.remove(test_file)
                    
                    checks.append({
                        'path': str(logs_dir),
                        'permission': 'write',
                        'status': 'ok'
                    })
                except Exception as e:
                    checks.append({
                        'path': str(logs_dir),
                        'permission': 'write',
                        'status': 'error',
                        'error': str(e)
                    })
            else:
                checks.append({
                    'path': str(logs_dir),
                    'status': 'missing',
                    'message': 'Dossier logs manquant'
                })
            
            all_permissions_ok = all(check['status'] == 'ok' for check in checks)
            
            return {
                'status': 'ok' if all_permissions_ok else 'error',
                'checks': checks
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }