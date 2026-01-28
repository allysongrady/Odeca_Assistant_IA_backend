"""
Commande Django pour diagnostiquer les problèmes de l'API Starlink
"""
import sys
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from django.core.cache import cache
import requests


class Command(BaseCommand):
    help = 'Diagnostique les problèmes de l\'API Starlink'
    
    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('🔍 Diagnostic de l\'API Starlink')
        )
        
        # 1. Vérification des settings
        self.stdout.write('\n📋 1. Vérification des settings...')
        self._check_settings()
        
        # 2. Vérification des imports
        self.stdout.write('\n📦 2. Vérification des imports...')
        self._check_imports()
        
        # 3. Vérification du cache
        self.stdout.write('\n💾 3. Vérification du cache...')
        self._check_cache()
        
        # 4. Vérification des logs
        self.stdout.write('\n📝 4. Vérification des logs...')
        self._check_logs()
        
        # 5. Test de connectivité réseau
        self.stdout.write('\n🌐 5. Test de connectivité réseau...')
        self._check_network()
        
        self.stdout.write(
            self.style.SUCCESS('\n🎉 Diagnostic terminé!')
        )
    
    def _check_settings(self):
        """Vérification des paramètres de configuration"""
        try:
            required_settings = [
                'STARLINK_AUTH_URL',
                'STARLINK_API_BASE',
                'STARLINK_CLIENT_ID',
                'STARLINK_CLIENT_SECRET'
            ]
            
            for setting in required_settings:
                if hasattr(settings, setting):
                    value = getattr(settings, setting)
                    if value:
                        self.stdout.write(f'  ✅ {setting}: {"*" * 10}...{value[-10:]}')
                    else:
                        self.stdout.write(f'  ❌ {setting}: VIDE')
                else:
                    self.stdout.write(f'  ❌ {setting}: NON DÉFINI')
                    
        except Exception as e:
            self.stdout.write(f'  ❌ Erreur lors de la vérification des settings: {e}')
    
    def _check_imports(self):
        """Vérification des imports Python"""
        try:
            # Test des imports critiques
            imports_to_test = [
                ('requests', 'requests'),
                ('django.core.cache', 'cache'),
                ('rest_framework.views', 'APIView'),
                ('drf_spectacular.utils', 'extend_schema'),
            ]
            
            for module_name, import_item in imports_to_test:
                try:
                    if module_name == 'requests':
                        import requests
                        self.stdout.write(f'  ✅ requests: {requests.__version__}')
                    elif module_name == 'django.core.cache':
                        from django.core.cache import cache
                        self.stdout.write(f'  ✅ django.core.cache: OK')
                    elif module_name == 'rest_framework.views':
                        from rest_framework.views import APIView
                        self.stdout.write(f'  ✅ rest_framework.views: OK')
                    elif module_name == 'drf_spectacular.utils':
                        from drf_spectacular.utils import extend_schema
                        self.stdout.write(f'  ✅ drf_spectacular.utils: OK')
                except ImportError as e:
                    self.stdout.write(f'  ❌ {module_name}: {e}')
                    
        except Exception as e:
            self.stdout.write(f'  ❌ Erreur lors de la vérification des imports: {e}')
    
    def _check_cache(self):
        """Vérification du système de cache"""
        try:
            # Test du cache
            test_key = 'starlink_diagnostic_test'
            test_value = 'test_value_123'
            
            cache.set(test_key, test_value, 60)
            retrieved_value = cache.get(test_key)
            
            if retrieved_value == test_value:
                self.stdout.write('  ✅ Cache: Fonctionnel')
                cache.delete(test_key)
            else:
                self.stdout.write('  ❌ Cache: Dysfonctionnel')
                
        except Exception as e:
            self.stdout.write(f'  ❌ Erreur cache: {e}')
    
    def _check_logs(self):
        """Vérification des logs"""
        try:
            logs_dir = getattr(settings, 'BASE_DIR', '.') / 'logs'
            
            if os.path.exists(logs_dir):
                self.stdout.write(f'  ✅ Dossier logs: {logs_dir}')
                
                # Vérifier les permissions d'écriture
                test_file = logs_dir / 'test_write.tmp'
                try:
                    with open(test_file, 'w') as f:
                        f.write('test')
                    os.remove(test_file)
                    self.stdout.write('  ✅ Permissions d\'écriture: OK')
                except Exception as e:
                    self.stdout.write(f'  ❌ Permissions d\'écriture: {e}')
            else:
                self.stdout.write(f'  ❌ Dossier logs manquant: {logs_dir}')
                
        except Exception as e:
            self.stdout.write(f'  ❌ Erreur logs: {e}')
    
    def _check_network(self):
        """Test de connectivité réseau"""
        try:
            # Test de connectivité vers l'API Starlink
            auth_url = getattr(settings, 'STARLINK_AUTH_URL', '')
            
            if auth_url:
                try:
                    response = requests.get(auth_url, timeout=10)
                    self.stdout.write(f'  ✅ Connectivité Starlink: {response.status_code}')
                except requests.exceptions.RequestException as e:
                    self.stdout.write(f'  ❌ Connectivité Starlink: {e}')
            else:
                self.stdout.write('  ❌ URL Starlink non configurée')
                
            # Test de connectivité générale
            try:
                response = requests.get('https://httpbin.org/status/200', timeout=5)
                self.stdout.write(f'  ✅ Connectivité Internet: OK')
            except requests.exceptions.RequestException as e:
                self.stdout.write(f'  ❌ Connectivité Internet: {e}')
                
        except Exception as e:
            self.stdout.write(f'  ❌ Erreur réseau: {e}')