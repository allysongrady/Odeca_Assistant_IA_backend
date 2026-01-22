#!/usr/bin/env python
"""
Script de test pour vérifier le CRUD StarlinkTypeClient
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.audit_odecaBack.settings')
sys.path.append('audit_odecaBack')
django.setup()

from starlink_app.modules.starlink_type_client.models import StarlinkTypeClient

def test_crud():
    print("=== Test CRUD StarlinkTypeClient ===")
    
    # Test CREATE
    print("\n1. Test CREATE")
    try:
        type_client = StarlinkTypeClient(description="Client Test")
        print(f"✓ Modèle créé: {type_client}")
    except Exception as e:
        print(f"✗ Erreur CREATE: {e}")
    
    # Test READ (simulation)
    print("\n2. Test READ")
    try:
        # Simulation de lecture
        queryset = StarlinkTypeClient.objects.all()
        print(f"✓ QuerySet créé: {queryset.query}")
    except Exception as e:
        print(f"✗ Erreur READ: {e}")
    
    print("\n=== Test terminé ===")

if __name__ == "__main__":
    test_crud()