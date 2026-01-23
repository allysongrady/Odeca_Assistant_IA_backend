#!/usr/bin/env python
"""
Test script to demonstrate combined filtering and expansion functionality
"""
import requests
import json
from urllib.parse import urlencode

def test_combined_functionality():
    """Test combined filtering and expansion"""
    base_url = "http://127.0.0.1:8000/vision_indicateur_cible/"
    
    print("Testing Combined Filtering and Expansion Functionality")
    print("=" * 60)
    print("Make sure the Django server is running on http://127.0.0.1:8000")
    print()
    
    # Test cases combining filters and expansion
    test_cases = [
        {
            "name": "Basic Filter + Expand",
            "params": {
                "id_indicateur_effet": 7,
                "expand": "id_indicateur_effet"
            },
            "description": "Filter by indicateur effet ID and expand it"
        },
        {
            "name": "Hierarchical Filter + Nested Expand",
            "params": {
                "id_indicateur_effet__id_objectif": 6,
                "expand": "id_indicateur_effet.id_objectif"
            },
            "description": "Filter by objectif ID and expand nested objectif"
        },
        {
            "name": "Multiple Filters + Multiple Expands",
            "params": {
                "id_indicateur_effet__id_objectif": 6,
                "annee_val_reference": 2026,
                "expand": "id_indicateur_effet.id_objectif,frequence_id,responsable_id"
            },
            "description": "Multiple filters with multiple field expansions"
        },
        {
            "name": "Range Filter + Deep Expand",
            "params": {
                "val_reference__gte": 0,
                "val_reference__lte": 100,
                "expand": "id_indicateur_effet.id_objectif.id_pilier"
            },
            "description": "Range filter with deep hierarchical expansion"
        },
        {
            "name": "Text Filter + Expand",
            "params": {
                "code": "IC7",
                "expand": "id_indicateur_effet.id_objectif,id_indicateur_cible"
            },
            "description": "Text filter with multiple expansions"
        },
        {
            "name": "Complex Hierarchical Filter + Full Expand",
            "params": {
                "id_indicateur_effet__id_objectif__id_objectif__description": "OBJECTIF",
                "expand": "id_indicateur_effet.id_objectif.id_pilier,frequence_id,responsable_id,id_indicateur_cible"
            },
            "description": "Complex filter with comprehensive expansion"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"{i}. {test_case['name']}")
        print(f"   Description: {test_case['description']}")
        
        # Build URL with parameters
        url = f"{base_url}?{urlencode(test_case['params'])}"
        print(f"   URL: {url}")
        
        try:
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if 'results' in data and len(data['results']) > 0:
                    print(f"   ✓ Success! Found {len(data['results'])} results")
                    
                    # Analyze first result
                    first_item = data['results'][0]
                    print(f"   First result: ID={first_item.get('id')}, Code={first_item.get('code')}")
                    
                    # Check expansions
                    expansions_found = []
                    
                    if isinstance(first_item.get('id_indicateur_effet'), dict):
                        expansions_found.append('id_indicateur_effet')
                        
                        # Check nested expansions
                        if isinstance(first_item['id_indicateur_effet'].get('id_objectif'), dict):
                            expansions_found.append('id_indicateur_effet.id_objectif')
                            
                            if isinstance(first_item['id_indicateur_effet']['id_objectif'].get('id_pilier'), dict):
                                expansions_found.append('id_indicateur_effet.id_objectif.id_pilier')
                    
                    if isinstance(first_item.get('frequence_id'), dict):
                        expansions_found.append('frequence_id')
                    
                    if isinstance(first_item.get('responsable_id'), dict):
                        expansions_found.append('responsable_id')
                    
                    if isinstance(first_item.get('id_indicateur_cible'), dict):
                        expansions_found.append('id_indicateur_cible')
                    
                    if expansions_found:
                        print(f"   ✓ Expansions working: {', '.join(expansions_found)}")
                    else:
                        print("   ⚠ No expansions detected")
                    
                    # Show some expanded data
                    if 'id_indicateur_effet' in expansions_found:
                        ie = first_item['id_indicateur_effet']
                        print(f"   - Indicateur Effet: ID={ie.get('id')}, Code={ie.get('code')}")
                        
                        if 'id_indicateur_effet.id_objectif' in expansions_found:
                            obj = ie['id_objectif']
                            print(f"   - Objectif: ID={obj.get('id')}, Code={obj.get('code')}")
                            
                            if 'id_indicateur_effet.id_objectif.id_pilier' in expansions_found:
                                pilier = obj['id_pilier']
                                print(f"   - Pilier: ID={pilier.get('id')}, Code={pilier.get('code')}")
                
                else:
                    print("   ⚠ No results found with current filters")
                    
            else:
                print(f"   ✗ HTTP Error {response.status_code}")
                try:
                    error_data = response.json()
                    print(f"   Error details: {error_data}")
                except:
                    print(f"   Error text: {response.text[:200]}...")
                    
        except requests.exceptions.ConnectionError:
            print("   ✗ Connection failed - make sure Django server is running")
        except Exception as e:
            print(f"   ✗ Error: {e}")
        
        print("-" * 50)
        print()

def show_usage_examples():
    """Show practical usage examples"""
    print("\n" + "=" * 60)
    print("PRACTICAL USAGE EXAMPLES")
    print("=" * 60)
    
    examples = [
        {
            "use_case": "Find all indicators for a specific objective with full details",
            "url": "http://127.0.0.1:8000/vision_indicateur_cible/?id_indicateur_effet__id_objectif=6&expand=id_indicateur_effet.id_objectif.id_pilier,frequence_id,responsable_id"
        },
        {
            "use_case": "Get indicators by institution with hierarchy",
            "url": "http://127.0.0.1:8000/vision_indicateur_cible/?id_indicateur_effet__id_objectif__id_pilier__id_institution=1&expand=id_indicateur_effet.id_objectif.id_pilier"
        },
        {
            "use_case": "Find indicators by year range with details",
            "url": "http://127.0.0.1:8000/vision_indicateur_cible/?annee_val_reference__gte=2025&annee_val_reference__lte=2027&expand=id_indicateur_effet.id_objectif"
        },
        {
            "use_case": "Search by description with full expansion",
            "url": "http://127.0.0.1:8000/vision_indicateur_cible/?id_indicateur_effet__id_objectif__id_objectif__description=OBJECTIF&expand=id_indicateur_effet.id_objectif.id_pilier,id_indicateur_cible"
        },
        {
            "use_case": "Filter by responsible agency with context",
            "url": "http://127.0.0.1:8000/vision_indicateur_cible/?responsable_id__nom=Agence&expand=responsable_id,id_indicateur_effet.id_objectif"
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"\n{i}. {example['use_case']}")
        print(f"   URL: {example['url']}")
    
    print("\n" + "=" * 60)
    print("FILTER + EXPAND COMBINATIONS GUIDE")
    print("=" * 60)
    
    print("""
SYNTAX:
- Filters: ?field=value&field__lookup=value
- Expands: &expand=field1,field2.nested
- Combined: ?filter1=value1&filter2=value2&expand=field1.nested,field2

COMMON LOOKUPS:
- __gte, __lte: Greater/less than or equal (for numbers, dates)
- __icontains: Case-insensitive contains (for text)
- __in: In list of values

HIERARCHICAL PATHS:
- id_indicateur_effet__id_objectif: Filter by objectif through indicateur effet
- id_indicateur_effet__id_objectif__id_pilier: Filter by pilier through hierarchy
- id_indicateur_effet__id_objectif__id_objectif__description: Filter by global objectif description

EXPANSION PATHS:
- id_indicateur_effet: Expand indicateur effet
- id_indicateur_effet.id_objectif: Expand nested objectif
- id_indicateur_effet.id_objectif.id_pilier: Deep expansion to pilier level
""")

if __name__ == '__main__':
    test_combined_functionality()
    show_usage_examples()