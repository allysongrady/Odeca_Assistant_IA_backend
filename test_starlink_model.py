#!/usr/bin/env python
"""
Script de test pour vérifier l'accès au modèle StarlinkTypeClient
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
sys.path.append('audit_odecaBack')
django.setup()

from starlink_app.modules.starlink_type_client.models import StarlinkTypeClient

def test_model_access():
    print("=== Test d'accès au modèle StarlinkTypeClient ===")
    
    try:
        # Test de lecture
        print("\n1. Test de lecture des données existantes")
        types_client = StarlinkTypeClient.objects.all()
        print(f"✓ Nombre d'enregistrements trouvés: {types_client.count()}")
        
        for type_client in types_client:
            print(f"  - ID: {type_client.id}, Description: {type_client.description}")
        
        # Test de création
        print("\n2. Test de création d'un nouvel enregistrement")
        nouveau_type = StarlinkTypeClient(description="Client Test API")
        print(f"✓ Objet créé: {nouveau_type}")
        print(f"  Description: {nouveau_type.description}")
        
        print("\n=== Test terminé avec succès ===")
        
    except Exception as e:
        print(f"✗ Erreur lors du test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_model_access()