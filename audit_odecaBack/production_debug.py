#!/usr/bin/env python
"""
Script de diagnostic pour la production - à exécuter directement sur le serveur
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

def main():
    print("🔍 DIAGNOSTIC PRODUCTION STARLINK")
    print("=" * 50)
    
    # 1. Informations système
    print(f"\n📋 1. Informations système")
    print(f"   Python: {sys.version}")
    print(f"   Django: {django.get_version()}")
    print(f"   Plateforme: {sys.platform}")
    print(f"   Répertoire: {os.getcwd()}")
    
    # 2. Test des imports critiques
    print(f"\n📦 2. Test des imports")
    
    # Test requests
    try:
        import requests
        print(f"   ✅ requests: {requests.__version__}")
    except ImportError as e:
        print(f"   ❌ requests: {e}")
    
    # Test DRF
    try:
        import rest_framework
        print(f"   ✅ rest_framework: {rest_framework.VERSION}")
    except ImportError as e:
        print(f"   ❌ rest_framework: {e}")
    
    # Test drf_spectacular
    try:
        import drf_spectacular
        print(f"   ✅ drf_spectacular: OK")
    except ImportError as e:
        print(f"   ❌ drf_spectacular: {e}")
    
    # 3. Test de la configuration Django
    print(f"\n⚙️ 3. Configuration Django")
    try:
        from django.conf import settings
        print(f"   DEBUG: {getattr(settings, 'DEBUG', 'Non défini')}")
        print(f"   ALLOWED_HOSTS: {getattr(settings, 'ALLOWED_HOSTS', 'Non défini')}")
        
        # Configuration Starlink
        starlink_settings = [
            'STARLINK_AUTH_URL',
            'STARLINK_API_BASE', 
            'STARLINK_CLIENT_ID',
            'STARLINK_CLIENT_SECRET'
        ]
        
        for setting in starlink_settings:
            if hasattr(settings, setting):
                value = getattr(settings, setting)
                if value:
                    print(f"   ✅ {setting}: {'*' * 10}...{str(value)[-10:]}")
                else:
                    print(f"   ❌ {setting}: VIDE")
            else:
                print(f"   ❌ {setting}: NON DÉFINI")
                
    except Exception as e:
        print(f"   ❌ Erreur configuration: {e}")
    
    # 4. Test du cache
    print(f"\n💾 4. Test du cache")
    try:
        from django.core.cache import cache
        cache.set('test_key', 'test_value', 60)
        result = cache.get('test_key')
        cache.delete('test_key')
        
        if result == 'test_value':
            print(f"   ✅ Cache: Fonctionnel")
        else:
            print(f"   ❌ Cache: Dysfonctionnel")
    except Exception as e:
        print(f"   ❌ Cache: {e}")
    
    # 5. Test des URLs
    print(f"\n🌐 5. Test des URLs")
    try:
        from django.urls import reverse
        from django.test import Client
        
        client = Client()
        
        # Test endpoint ultra-minimal
        try:
            response = client.get('/starlink/test/')
            print(f"   ✅ /starlink/test/: {response.status_code}")
        except Exception as e:
            print(f"   ❌ /starlink/test/: {e}")
        
        # Test endpoint minimal
        try:
            response = client.get('/starlink/minimal/')
            print(f"   ✅ /starlink/minimal/: {response.status_code}")
        except Exception as e:
            print(f"   ❌ /starlink/minimal/: {e}")
            
    except Exception as e:
        print(f"   ❌ Test URLs: {e}")
    
    # 6. Test des services Starlink
    print(f"\n🛰️ 6. Test des services Starlink")
    try:
        from starlink_app.services.starlink_auth_service import StarlinkAuthService
        
        # Test de santé du service
        health = StarlinkAuthService.health_check()
        print(f"   Statut: {health.get('status', 'unknown')}")
        print(f"   Configuration: {health.get('configuration', 'unknown')}")
        print(f"   Cache: {health.get('cache', 'unknown')}")
        print(f"   Réseau: {health.get('network', 'unknown')}")
        
    except Exception as e:
        print(f"   ❌ Services Starlink: {e}")
    
    # 7. Test de connectivité réseau
    print(f"\n🌍 7. Test de connectivité")
    try:
        import requests
        
        # Test connectivité générale
        try:
            response = requests.get('https://httpbin.org/status/200', timeout=5)
            print(f"   ✅ Internet: {response.status_code}")
        except Exception as e:
            print(f"   ❌ Internet: {e}")
        
        # Test API Starlink
        try:
            from django.conf import settings
            auth_url = getattr(settings, 'STARLINK_AUTH_URL', '')
            if auth_url:
                response = requests.head(auth_url, timeout=10)
                print(f"   ✅ Starlink API: {response.status_code}")
            else:
                print(f"   ❌ Starlink API: URL non configurée")
        except Exception as e:
            print(f"   ❌ Starlink API: {e}")
            
    except Exception as e:
        print(f"   ❌ Test connectivité: {e}")
    
    # 8. Permissions de fichiers
    print(f"\n🔐 8. Permissions de fichiers")
    try:
        logs_dir = 'logs'
        
        if os.path.exists(logs_dir):
            print(f"   ✅ Dossier logs existe: {logs_dir}")
            
            # Test d'écriture
            test_file = os.path.join(logs_dir, 'production_test.tmp')
            try:
                with open(test_file, 'w') as f:
                    f.write('test')
                os.remove(test_file)
                print(f"   ✅ Écriture logs: OK")
            except Exception as e:
                print(f"   ❌ Écriture logs: {e}")
        else:
            print(f"   ❌ Dossier logs manquant: {logs_dir}")
            
    except Exception as e:
        print(f"   ❌ Permissions: {e}")
    
    print(f"\n🎉 Diagnostic terminé!")
    print(f"\nPour plus d'informations, consultez les logs Django et du serveur web.")

if __name__ == '__main__':
    main()