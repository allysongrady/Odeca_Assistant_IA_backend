#!/usr/bin/env python
"""
Test script to demonstrate hierarchical filtering functionality
"""
import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

from rest_framework.test import APIRequestFactory
from rest_framework.request import Request
from vison_app.modules.vision_indicateur_cible.views import vision_indicateur_cibleAPIView
from vison_app.modules.vision_indicateur_cible.models import vision_indicateur_cible

def test_hierarchical_filters():
    """Test hierarchical filtering functionality"""
    print("Testing hierarchical filtering functionality...")
    print("=" * 60)
    
    # Create a DRF request factory
    factory = APIRequestFactory()
    
    # Test cases for hierarchical filtering
    test_cases = [
        {
            "name": "Filter by Indicateur Effet ID",
            "params": "id_indicateur_effet=7",
            "description": "Filter by specific indicateur effet ID"
        },
        {
            "name": "Filter by Objectif ID", 
            "params": "id_indicateur_effet__id_objectif=6",
            "description": "Filter by specific objectif ID through hierarchy"
        },
        {
            "name": "Filter by Objectif Description",
            "params": "id_indicateur_effet__id_objectif__id_objectif__description=OBJECTIF",
            "description": "Filter by objectif description containing 'OBJECTIF'"
        },
        {
            "name": "Filter by Pilier ID",
            "params": "id_indicateur_effet__id_objectif__id_pilier=7",
            "description": "Filter by specific pilier ID through hierarchy"
        },
        {
            "name": "Filter by Code (contains)",
            "params": "code=IC7",
            "description": "Filter by code containing 'IC7'"
        },
        {
            "name": "Filter by Year Range",
            "params": "annee_val_reference__gte=2025&annee_val_reference__lte=2027",
            "description": "Filter by year range (2025-2027)"
        },
        {
            "name": "Filter by Value Range",
            "params": "val_reference__gte=0&val_reference__lte=100",
            "description": "Filter by reference value range (0-100)"
        },
        {
            "name": "Combined Hierarchical Filter",
            "params": "id_indicateur_effet__id_objectif=6&annee_val_reference=2026",
            "description": "Combine objectif filter with year filter"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. {test_case['name']}")
        print(f"   Description: {test_case['description']}")
        print(f"   Parameters: {test_case['params']}")
        
        try:
            # Create request with filter parameters
            django_request = factory.get(f'/vision_indicateur_cible/?{test_case["params"]}')
            request = Request(django_request)
            
            # Create view instance
            view = vision_indicateur_cibleAPIView()
            view.request = request
            view.action = 'list'
            
            # Get filtered queryset
            queryset = view.get_queryset()
            filtered_queryset = view.filter_queryset(queryset)
            
            count = filtered_queryset.count()
            print(f"   ✓ Filter applied successfully. Found {count} results")
            
            if count > 0:
                # Show first result details
                first_obj = filtered_queryset.first()
                print(f"   First result: ID={first_obj.id}, Code={first_obj.code}")
                
                # Show hierarchical data if available
                if first_obj.id_indicateur_effet:
                    print(f"   - Indicateur Effet ID: {first_obj.id_indicateur_effet.id}")
                    if first_obj.id_indicateur_effet.id_objectif:
                        print(f"   - Objectif ID: {first_obj.id_indicateur_effet.id_objectif.id}")
                        if hasattr(first_obj.id_indicateur_effet.id_objectif, 'id_pilier') and first_obj.id_indicateur_effet.id_objectif.id_pilier:
                            print(f"   - Pilier ID: {first_obj.id_indicateur_effet.id_objectif.id_pilier}")
            
        except Exception as e:
            print(f"   ✗ Filter failed: {e}")
            import traceback
            traceback.print_exc()
        
        print("-" * 50)

def test_api_filter_examples():
    """Show API URL examples for hierarchical filtering"""
    print("\n" + "=" * 60)
    print("API URL EXAMPLES FOR HIERARCHICAL FILTERING")
    print("=" * 60)
    
    base_url = "http://127.0.0.1:8000/vision_indicateur_cible/"
    
    examples = [
        {
            "description": "Filter by specific indicateur effet",
            "url": f"{base_url}?id_indicateur_effet=7"
        },
        {
            "description": "Filter by objectif through hierarchy",
            "url": f"{base_url}?id_indicateur_effet__id_objectif=6"
        },
        {
            "description": "Filter by objectif description containing text",
            "url": f"{base_url}?id_indicateur_effet__id_objectif__id_objectif__description=OBJECTIF"
        },
        {
            "description": "Filter by pilier through hierarchy",
            "url": f"{base_url}?id_indicateur_effet__id_objectif__id_pilier=7"
        },
        {
            "description": "Filter by code containing text",
            "url": f"{base_url}?code=IC7"
        },
        {
            "description": "Filter by year range",
            "url": f"{base_url}?annee_val_reference__gte=2025&annee_val_reference__lte=2027"
        },
        {
            "description": "Combine filters with expand",
            "url": f"{base_url}?id_indicateur_effet__id_objectif=6&expand=id_indicateur_effet.id_objectif"
        },
        {
            "description": "Complex filtering with multiple hierarchy levels",
            "url": f"{base_url}?id_indicateur_effet__id_objectif__id_pilier=7&val_reference__gte=0&expand=id_indicateur_effet.id_objectif.id_pilier"
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n{i}. {example['description']}")
        print(f"   URL: {example['url']}")
    
    print("\n" + "=" * 60)
    print("AVAILABLE HIERARCHICAL FILTER FIELDS:")
    print("=" * 60)
    
    filter_categories = {
        "Direct Fields": [
            "id", "code", "source_collecte", "val_reference", "annee_val_reference"
        ],
        "Range Filters": [
            "val_reference__gte", "val_reference__lte", 
            "annee_val_reference__gte", "annee_val_reference__lte"
        ],
        "Indicateur Effet Hierarchy": [
            "id_indicateur_effet",
            "id_indicateur_effet__code",
            "id_indicateur_effet__id_indicateur_effet__description"
        ],
        "Objectif Hierarchy": [
            "id_indicateur_effet__id_objectif",
            "id_indicateur_effet__id_objectif__code",
            "id_indicateur_effet__id_objectif__id_objectif__description"
        ],
        "Pilier Hierarchy": [
            "id_indicateur_effet__id_objectif__id_pilier",
            "id_indicateur_effet__id_objectif__id_pilier__code",
            "id_indicateur_effet__id_objectif__id_pilier__id_pilier__description"
        ],
        "Institution Hierarchy": [
            "id_indicateur_effet__id_objectif__id_pilier__id_institution",
            "id_indicateur_effet__id_objectif__id_pilier__id_institution__nom",
            "id_indicateur_effet__id_objectif__id_pilier__id_institution__code"
        ],
        "Related Fields": [
            "frequence_id", "frequence_id__nom",
            "responsable_id", "responsable_id__nom",
            "id_indicateur_cible", "id_indicateur_cible__description"
        ]
    }
    
    for category, fields in filter_categories.items():
        print(f"\n{category}:")
        for field in fields:
            print(f"  - {field}")

if __name__ == '__main__':
    test_hierarchical_filters()
    test_api_filter_examples()