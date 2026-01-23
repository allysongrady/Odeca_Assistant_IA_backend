#!/usr/bin/env python
"""
Test script to demonstrate correct API expand usage
"""
import os
import sys
import django
import requests
import json

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'audit_odecaBack.settings')
django.setup()

def test_api_calls():
    """Test actual API calls"""
    base_url = "http://127.0.0.1:8000"
    
    print("Testing API expand functionality...")
    print("Make sure the Django server is running on http://127.0.0.1:8000")
    print()
    
    # Test cases
    test_cases = [
        {
            "name": "Basic expand",
            "url": f"{base_url}/vision_indicateur_cible/?expand=id_indicateur_effet",
            "description": "Expand id_indicateur_effet field"
        },
        {
            "name": "Nested expand", 
            "url": f"{base_url}/vision_indicateur_cible/?expand=id_indicateur_effet.id_objectif",
            "description": "Expand nested id_objectif field"
        },
        {
            "name": "Multiple expands (NO SPACES)",
            "url": f"{base_url}/vision_indicateur_cible/?expand=id_indicateur_effet,id_indicateur_effet.id_objectif",
            "description": "Multiple expands without spaces"
        },
        {
            "name": "Multiple expands with other fields",
            "url": f"{base_url}/vision_indicateur_cible/?expand=id_indicateur_effet,frequence_id,responsable_id",
            "description": "Expand multiple different fields"
        }
    ]
    
    for test_case in test_cases:
        print(f"Testing: {test_case['name']}")
        print(f"Description: {test_case['description']}")
        print(f"URL: {test_case['url']}")
        
        try:
            response = requests.get(test_case['url'], timeout=10)
            if response.status_code == 200:
                data = response.json()
                if 'results' in data and len(data['results']) > 0:
                    first_item = data['results'][0]
                    print(f"✓ Success! First item ID: {first_item.get('id')}")
                    
                    # Check expansions
                    if 'id_indicateur_effet' in test_case['url']:
                        if isinstance(first_item.get('id_indicateur_effet'), dict):
                            print("  ✓ id_indicateur_effet expanded")
                            if 'id_objectif' in test_case['url'] and isinstance(first_item['id_indicateur_effet'].get('id_objectif'), dict):
                                print("  ✓ id_objectif nested expansion successful")
                        else:
                            print(f"  ✗ id_indicateur_effet not expanded: {type(first_item.get('id_indicateur_effet'))}")
                    
                    if 'frequence_id' in test_case['url']:
                        if isinstance(first_item.get('frequence_id'), dict):
                            print("  ✓ frequence_id expanded")
                        else:
                            print(f"  ✗ frequence_id not expanded: {type(first_item.get('frequence_id'))}")
                            
                    if 'responsable_id' in test_case['url']:
                        if isinstance(first_item.get('responsable_id'), dict):
                            print("  ✓ responsable_id expanded")
                        else:
                            print(f"  ✗ responsable_id not expanded: {type(first_item.get('responsable_id'))}")
                else:
                    print("✗ No results found")
            else:
                print(f"✗ HTTP Error {response.status_code}: {response.text}")
        except requests.exceptions.ConnectionError:
            print("✗ Connection failed - make sure Django server is running")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        print("-" * 50)
        print()

if __name__ == '__main__':
    test_api_calls()