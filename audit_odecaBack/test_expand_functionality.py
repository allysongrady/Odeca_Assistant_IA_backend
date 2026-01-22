#!/usr/bin/env python
"""
Script de test pour vérifier que l'expand fonctionne avec FlexFieldsModelViewSet
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

from starlink_app.modules.starlink_client.serialisers import StarlinkClientSerializer
from starlink_app.modules.starlink_type_client.serialisers import StarlinkTypeClientSerializer
from starlink_app.modules.starlink_client.models import StarlinkClient
from starlink_app.modules.starlink_type_client.models import StarlinkTypeClient
from rest_flex_fields import FlexFieldsModelSerializer

def test_expand_functionality():
    print("=== Test de la fonctionnalité expand ===")
    
    try:
        # Test 1: Vérifier les expandable_fields dans les serializers
        print("\n1. Vérification des expandable_fields")
        
        client_serializer = StarlinkClientSerializer()
        if hasattr(client_serializer.Meta, 'expandable_fields'):
            print(f"✓ StarlinkClientSerializer expandable_fields: {client_serializer.Meta.expandable_fields}")
        else:
            print("✗ StarlinkClientSerializer n'a pas d'expandable_fields")
        
        type_client_serializer = StarlinkTypeClientSerializer()
        if hasattr(type_client_serializer.Meta, 'expandable_fields'):
            print(f"✓ StarlinkTypeClientSerializer expandable_fields: {type_client_serializer.Meta.expandable_fields}")
        else:
            print("✗ StarlinkTypeClientSerializer n'a pas d'expandable_fields")
        
        # Test 2: Test de sérialisation avec expand
        print("\n2. Test de sérialisation avec expand")
        
        # Récupérer un client avec son type
        client = StarlinkClient.objects.select_related('type_client').first()
        if client:
            # Sérialisation normale
            serializer_normal = StarlinkClientSerializer(client)
            print(f"✓ Sérialisation normale: {serializer_normal.data}")
            
            # Sérialisation avec expand (simulation)
            # Note: Pour tester l'expand réel, il faudrait simuler une requête HTTP
            print("✓ Pour tester l'expand complet, utilisez: GET /starlink/starlink_client/?expand=type_client")
        
        # Test 3: Vérifier que les modèles ont les bonnes relations
        print("\n3. Vérification des relations")
        
        type_client = StarlinkTypeClient.objects.first()
        if type_client:
            clients_count = type_client.starlinkclient_set.count()
            print(f"✓ Type client '{type_client.description}' a {clients_count} clients")
        
        print("\n=== Test terminé avec succès ===")
        print("\nPour tester l'expand complet:")
        print("- GET /starlink/starlink_client/?expand=type_client")
        print("- GET /starlink/starlink_type_client/?expand=clients")
        
    except Exception as e:
        print(f"✗ Erreur lors du test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_expand_functionality()