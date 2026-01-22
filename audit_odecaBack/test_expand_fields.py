#!/usr/bin/env python
"""
Script de test pour vérifier les expand_fields
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

from starlink_app.modules.starlink_client.views import StarlinkClientAPIView
from starlink_app.modules.starlink_type_client.views import StarlinkTypeClientAPIView

def test_expand_fields():
    print("=== Test des expand_fields ===")
    
    try:
        # Test 1: Vérifier les expand_fields de StarlinkClientAPIView
        print("\n1. StarlinkClientAPIView expand_fields:")
        client_view = StarlinkClientAPIView()
        if hasattr(client_view, 'expand_fields'):
            print(f"✓ Expand fields disponibles: {client_view.expand_fields}")
        else:
            print("✗ Aucun expand_fields défini")
        
        # Test 2: Vérifier les expand_fields de StarlinkTypeClientAPIView
        print("\n2. StarlinkTypeClientAPIView expand_fields:")
        type_client_view = StarlinkTypeClientAPIView()
        if hasattr(type_client_view, 'expand_fields'):
            print(f"✓ Expand fields disponibles: {type_client_view.expand_fields}")
        else:
            print("✗ Aucun expand_fields défini")
        
        # Test 3: Vérifier les autres attributs utiles pour l'API
        print("\n3. Autres attributs API:")
        
        print(f"StarlinkClientAPIView:")
        print(f"  - search_fields: {client_view.search_fields}")
        print(f"  - ordering_fields: {client_view.ordering_fields}")
        print(f"  - ordering: {client_view.ordering}")
        
        print(f"StarlinkTypeClientAPIView:")
        print(f"  - search_fields: {type_client_view.search_fields}")
        print(f"  - ordering_fields: {type_client_view.ordering_fields}")
        print(f"  - ordering: {type_client_view.ordering}")
        
        print("\n=== Test terminé avec succès ===")
        
    except Exception as e:
        print(f"✗ Erreur lors du test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_expand_fields()