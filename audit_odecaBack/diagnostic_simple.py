#!/usr/bin/env python3
"""
Script de diagnostic simple pour identifier le problème de production
"""

def test_imports():
    """Test des imports critiques"""
    print("=== TEST DES IMPORTS ===")
    
    try:
        import requests
        print("✅ requests: OK")
    except ImportError as e:
        print(f"❌ requests: MANQUANT - {e}")
        return False
    
    try:
        import rest_framework
        print("✅ rest_framework: OK")
    except ImportError as e:
        print(f"❌ rest_framework: MANQUANT - {e}")
        return False
    
    try:
        from django.core.cache import cache
        print("✅ django.core.cache: OK")
    except ImportError as e:
        print(f"❌ django.core.cache: MANQUANT - {e}")
        return False
    
    return True

def test_directories():
    """Test des répertoires nécessaires"""
    print("\n=== TEST DES RÉPERTOIRES ===")
    import os
    
    logs_dir = "logs"
    if os.path.exists(logs_dir):
        print(f"✅ {logs_dir}: EXISTS")
        if os.access(logs_dir, os.W_OK):
            print(f"✅ {logs_dir}: WRITABLE")
        else:
            print(f"❌ {logs_dir}: NOT WRITABLE")
            return False
    else:
        print(f"❌ {logs_dir}: MISSING")
        try:
            os.makedirs(logs_dir)
            print(f"✅ {logs_dir}: CREATED")
        except Exception as e:
            print(f"❌ {logs_dir}: CANNOT CREATE - {e}")
            return False
    
    return True

def test_settings():
    """Test de la configuration Django"""
    print("\n=== TEST DE LA CONFIGURATION ===")
    
    try:
        import os
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
        
        import django
        django.setup()
        
        from django.conf import settings
        
        # Test des settings Starlink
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
                    print(f"✅ {setting}: OK")
                else:
                    print(f"❌ {setting}: EMPTY")
            else:
                print(f"❌ {setting}: MISSING")
        
        # Test du cache
        try:
            from django.core.cache import cache
            cache.set('test', 'ok', 60)
            if cache.get('test') == 'ok':
                print("✅ CACHE: OK")
                cache.delete('test')
            else:
                print("❌ CACHE: NOT WORKING")
        except Exception as e:
            print(f"❌ CACHE: ERROR - {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ DJANGO SETUP: ERROR - {e}")
        return False

def test_starlink_import():
    """Test spécifique des imports Starlink"""
    print("\n=== TEST DES IMPORTS STARLINK ===")
    
    try:
        import os
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
        
        import django
        django.setup()
        
        from starlink_app.services.starlink_auth_service import StarlinkAuthService
        print("✅ StarlinkAuthService: OK")
        
        from starlink_app.services.starlink_billing_service import StarlinkBillingService
        print("✅ StarlinkBillingService: OK")
        
        from starlink_app.views.starlink_usage_view import StarlinkUsageAPIView
        print("✅ StarlinkUsageAPIView: OK")
        
        return True
        
    except Exception as e:
        print(f"❌ STARLINK IMPORTS: ERROR - {e}")
        import traceback
        print(f"Traceback: {traceback.format_exc()}")
        return False

if __name__ == "__main__":
    print("🔍 DIAGNOSTIC DE PRODUCTION STARLINK")
    print("=" * 50)
    
    all_ok = True
    
    all_ok &= test_imports()
    all_ok &= test_directories()
    all_ok &= test_settings()
    all_ok &= test_starlink_import()
    
    print("\n" + "=" * 50)
    if all_ok:
        print("✅ TOUS LES TESTS PASSENT - Le problème est ailleurs")
    else:
        print("❌ PROBLÈMES DÉTECTÉS - Voir les erreurs ci-dessus")
    
    print("\n🚀 COMMANDES À EXÉCUTER SI PROBLÈMES:")
    print("pip install requests")
    print("mkdir -p logs")
    print("chmod 755 logs")