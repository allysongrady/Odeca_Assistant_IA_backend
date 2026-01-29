#!/usr/bin/env python
"""
Script pour identifier les différences entre local et production
"""
import os
import sys
import subprocess

def check_python_packages():
    """Vérifier les packages Python installés"""
    print("📦 PACKAGES PYTHON")
    print("-" * 30)
    
    required_packages = [
        'django',
        'djangorestframework', 
        'requests',
        'drf-spectacular',
        'django-cors-headers',
        'django-filter'
    ]
    
    for package in required_packages:
        try:
            result = subprocess.run([sys.executable, '-m', 'pip', 'show', package], 
                                  capture_output=True, text=True)
            if result.returncode == 0:
                lines = result.stdout.split('\n')
                version_line = [line for line in lines if line.startswith('Version:')]
                version = version_line[0].split(': ')[1] if version_line else 'unknown'
                print(f"✅ {package}: {version}")
            else:
                print(f"❌ {package}: NON INSTALLÉ")
        except Exception as e:
            print(f"❌ {package}: ERREUR - {e}")

def check_environment_variables():
    """Vérifier les variables d'environnement"""
    print(f"\n🌍 VARIABLES D'ENVIRONNEMENT")
    print("-" * 30)
    
    env_vars = [
        'DJANGO_SETTINGS_MODULE',
        'PYTHONPATH',
        'PATH'
    ]
    
    for var in env_vars:
        value = os.environ.get(var, 'NON DÉFINIE')
        if len(value) > 100:
            value = value[:50] + '...' + value[-50:]
        print(f"{var}: {value}")

def check_file_permissions():
    """Vérifier les permissions de fichiers"""
    print(f"\n🔐 PERMISSIONS DE FICHIERS")
    print("-" * 30)
    
    paths_to_check = [
        '.',
        'logs',
        'starlink_app',
        'starlink_app/services',
        'starlink_app/views'
    ]
    
    for path in paths_to_check:
        if os.path.exists(path):
            stat = os.stat(path)
            permissions = oct(stat.st_mode)[-3:]
            print(f"{path}: {permissions}")
        else:
            print(f"{path}: N'EXISTE PAS")

def check_django_setup():
    """Vérifier la configuration Django"""
    print(f"\n⚙️ CONFIGURATION DJANGO")
    print("-" * 30)
    
    try:
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
        import django
        django.setup()
        
        from django.conf import settings
        
        print(f"DEBUG: {getattr(settings, 'DEBUG', 'NON DÉFINI')}")
        print(f"ALLOWED_HOSTS: {getattr(settings, 'ALLOWED_HOSTS', 'NON DÉFINI')}")
        
        # Apps installées
        installed_apps = getattr(settings, 'INSTALLED_APPS', [])
        starlink_in_apps = 'starlink_app' in installed_apps
        print(f"starlink_app dans INSTALLED_APPS: {starlink_in_apps}")
        
        # Middleware
        middleware = getattr(settings, 'MIDDLEWARE', [])
        cors_middleware = any('cors' in m.lower() for m in middleware)
        print(f"CORS middleware: {cors_middleware}")
        
    except Exception as e:
        print(f"❌ Erreur Django setup: {e}")

def check_urls():
    """Vérifier la configuration des URLs"""
    print(f"\n🌐 CONFIGURATION DES URLS")
    print("-" * 30)
    
    try:
        from django.urls import get_resolver
        from django.urls.exceptions import Resolver404
        
        resolver = get_resolver()
        
        # Tester quelques URLs
        test_urls = [
            '/starlink/',
            '/starlink/test/',
            '/starlink/minimal/',
            '/starlink/usage/'
        ]
        
        for url in test_urls:
            try:
                match = resolver.resolve(url)
                print(f"✅ {url}: {match.func.__name__}")
            except Resolver404:
                print(f"❌ {url}: NON TROUVÉE")
            except Exception as e:
                print(f"❌ {url}: ERREUR - {e}")
                
    except Exception as e:
        print(f"❌ Erreur URLs: {e}")

def main():
    print("🔍 VÉRIFICATION DES DIFFÉRENCES LOCAL/PRODUCTION")
    print("=" * 60)
    
    check_python_packages()
    check_environment_variables()
    check_file_permissions()
    check_django_setup()
    check_urls()
    
    print(f"\n💡 RECOMMANDATIONS:")
    print("1. Comparez ces résultats avec votre environnement local")
    print("2. Vérifiez que tous les packages requis sont installés")
    print("3. Assurez-vous que les permissions de fichiers sont correctes")
    print("4. Vérifiez les logs du serveur web (Nginx/Apache)")
    print("5. Consultez les logs Django pour plus de détails")

if __name__ == '__main__':
    main()