#!/usr/bin/env python3
"""
Test d'importation du ViewSet
"""

import os
import sys
import django

# Configuration Django
sys.path.append('.')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

def test_viewset_import():
    print("🔍 Test d'importation du ViewSet")
    print("=" * 40)
    
    try:
        from starlink_app.modules.starlink_client_kit_abonnement.views import StarlinkClientKitAbonnementAPIView
        print("✅ Import du ViewSet réussi")
        
        # Vérifier que c'est bien un ViewSet
        from rest_framework import viewsets
        if issubclass(StarlinkClientKitAbonnementAPIView, viewsets.ModelViewSet):
            print("✅ C'est bien un ModelViewSet")
        else:
            print("❌ Ce n'est pas un ModelViewSet")
            
        # Vérifier le modèle
        try:
            model = StarlinkClientKitAbonnementAPIView.queryset.model
            print(f"✅ Modèle: {model.__name__}")
        except Exception as e:
            print(f"❌ Erreur modèle: {e}")
            
        # Vérifier le serializer
        try:
            serializer = StarlinkClientKitAbonnementAPIView.serializer_class
            print(f"✅ Serializer: {serializer.__name__}")
        except Exception as e:
            print(f"❌ Erreur serializer: {e}")
            
    except ImportError as e:
        print(f"❌ Erreur d'import: {e}")
    except Exception as e:
        print(f"❌ Erreur: {e}")
    
    # Test du router
    print("\n🔍 Test du router")
    try:
        from starlink_app.urls import router
        print(f"✅ Router importé avec {len(router.registry)} ViewSets")
        
        # Chercher notre ViewSet
        found = False
        for prefix, viewset, basename in router.registry:
            if prefix == "starlink_client_kit_abonnement":
                print(f"✅ ViewSet trouvé: {prefix} -> {viewset.__name__}")
                found = True
                break
        
        if not found:
            print("❌ ViewSet non trouvé dans le router")
            print("ViewSets enregistrés:")
            for prefix, viewset, basename in router.registry:
                print(f"  - {prefix}")
                
    except Exception as e:
        print(f"❌ Erreur router: {e}")
    
    print("\n" + "=" * 40)
    print("✅ Test terminé")

if __name__ == "__main__":
    test_viewset_import()