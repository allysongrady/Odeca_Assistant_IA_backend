#!/usr/bin/env python
"""
Script de test pour vérifier l'accès au modèle StarlinkClient
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

from starlink_app.modules.starlink_client.models import StarlinkClient
from starlink_app.modules.starlink_type_client.models import StarlinkTypeClient

def test_starlink_client():
    print("=== Test d'accès au modèle StarlinkClient ===")
    
    try:
        # Test de lecture
        print("\n1. Test de lecture des clients existants")
        clients = StarlinkClient.objects.all()
        print(f"✓ Nombre de clients trouvés: {clients.count()}")
        
        for client in clients:
            type_desc = client.type_client.description if client.type_client else "Non défini"
            print(f"  - ID: {client.id}, Nom: {client.nom}, Type: {type_desc}")
            print(f"    Tel: {client.telephone}, Email: {client.email}")
        
        # Test avec select_related pour optimiser les requêtes
        print("\n2. Test avec select_related")
        clients_optimized = StarlinkClient.objects.select_related('type_client').all()
        for client in clients_optimized:
            type_desc = client.type_client.description if client.type_client else "Non défini"
            print(f"  - {client.nom} ({type_desc})")
        
        # Test de filtrage
        print("\n3. Test de filtrage par type de client")
        type_entreprise = StarlinkTypeClient.objects.filter(description__icontains='Entreprise').first()
        if type_entreprise:
            clients_entreprise = StarlinkClient.objects.filter(type_client=type_entreprise)
            print(f"✓ Clients entreprise: {clients_entreprise.count()}")
            for client in clients_entreprise:
                print(f"  - {client.nom}")
        
        print("\n=== Test terminé avec succès ===")
        
    except Exception as e:
        print(f"✗ Erreur lors du test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_starlink_client()