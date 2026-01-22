#!/usr/bin/env python
"""
Script de test pour vérifier les fonctionnalités avancées de l'API Starlink
"""
import os
import sys
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

from starlink_app.modules.starlink_client.models import StarlinkClient
from starlink_app.modules.starlink_type_client.models import StarlinkTypeClient
from starlink_app.modules.starlink_client.serialisers import StarlinkClientSerializer
from starlink_app.modules.starlink_type_client.serialisers import StarlinkTypeClientSerializer

def test_api_features():
    print("=== Test des fonctionnalités avancées de l'API Starlink ===")
    
    try:
        # Test 1: Serializers avec expand
        print("\n1. Test des serializers avec expand")
        
        # Test StarlinkTypeClient avec comptage
        type_client = StarlinkTypeClient.objects.first()
        if type_client:
            serializer = StarlinkTypeClientSerializer(type_client)
            print(f"✓ Type client: {serializer.data}")
        
        # Test StarlinkClient avec relations
        client = StarlinkClient.objects.select_related('type_client').first()
        if client:
            serializer = StarlinkClientSerializer(client)
            print(f"✓ Client: {serializer.data}")
        
        # Test 2: Filtres avancés
        print("\n2. Test des filtres avancés")
        
        # Filtrer par type de client
        clients_entreprise = StarlinkClient.objects.filter(type_client__description__icontains='Entreprise')
        print(f"✓ Clients entreprise: {clients_entreprise.count()}")
        
        # Filtrer par recherche globale (simulation)
        from django.db.models import Q
        search_term = "Jean"
        clients_search = StarlinkClient.objects.filter(
            Q(nom__icontains=search_term) |
            Q(email__icontains=search_term) |
            Q(telephone__icontains=search_term)
        )
        print(f"✓ Clients trouvés avec '{search_term}': {clients_search.count()}")
        
        # Test 3: Optimisation des requêtes
        print("\n3. Test d'optimisation des requêtes")
        
        # Avec select_related
        clients_optimized = StarlinkClient.objects.select_related('type_client').all()
        print(f"✓ Clients avec select_related: {clients_optimized.count()}")
        
        # Types avec prefetch_related
        types_with_clients = StarlinkTypeClient.objects.prefetch_related('starlinkclient_set').all()
        print(f"✓ Types avec prefetch_related: {types_with_clients.count()}")
        
        # Test 4: Statistiques
        print("\n4. Test des statistiques")
        
        from django.db.models import Count
        types_with_count = StarlinkTypeClient.objects.annotate(
            clients_count=Count('starlinkclient')
        ).all()
        
        for type_client in types_with_count:
            print(f"  - {type_client.description}: {type_client.clients_count} clients")
        
        print("\n=== Test terminé avec succès ===")
        
    except Exception as e:
        print(f"✗ Erreur lors du test: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_api_features()