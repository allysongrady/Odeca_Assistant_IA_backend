#!/usr/bin/env python
"""
Test script to verify the expand functionality for vision_indicateur_cible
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

def test_expand_functionality():
    """Test the expand functionality"""
    print("Testing expand functionality...")
    
    # Create a DRF request factory
    factory = APIRequestFactory()
    
    # Test 1: Basic expand
    print("\n1. Testing basic expand: id_indicateur_effet")
    django_request = factory.get('/vision_indicateur_cible/?expand=id_indicateur_effet')
    request = Request(django_request)
    view = vision_indicateur_cibleAPIView()
    view.request = request
    view.action = 'list'
    
    try:
        queryset = view.get_queryset()
        serializer_class = view.get_serializer_class()
        
        # Get first object
        obj = queryset.first()
        if obj:
            serializer = serializer_class(obj, context={'request': request})
            data = serializer.data
            print(f"✓ Basic expand works. Object ID: {data['id']}")
            print(f"  id_indicateur_effet type: {type(data.get('id_indicateur_effet', 'Not found'))}")
            if isinstance(data.get('id_indicateur_effet'), dict):
                print(f"  ✓ id_indicateur_effet expanded successfully")
            else:
                print(f"  ✗ id_indicateur_effet not expanded (value: {data.get('id_indicateur_effet')})")
        else:
            print("✗ No objects found")
    except Exception as e:
        print(f"✗ Basic expand failed: {e}")
        import traceback
        traceback.print_exc()
    
    # Test 2: Nested expand
    print("\n2. Testing nested expand: id_indicateur_effet.id_objectif")
    django_request = factory.get('/vision_indicateur_cible/?expand=id_indicateur_effet.id_objectif')
    request = Request(django_request)
    view = vision_indicateur_cibleAPIView()
    view.request = request
    view.action = 'list'
    
    try:
        queryset = view.get_queryset()
        serializer_class = view.get_serializer_class()
        
        # Get first object
        obj = queryset.first()
        if obj:
            serializer = serializer_class(obj, context={'request': request})
            data = serializer.data
            print(f"✓ Nested expand works. Object ID: {data['id']}")
            
            # Check if nested expansion worked
            id_indicateur_effet = data.get('id_indicateur_effet')
            if isinstance(id_indicateur_effet, dict):
                id_objectif = id_indicateur_effet.get('id_objectif')
                if isinstance(id_objectif, dict):
                    print(f"  ✓ Nested expansion successful: id_objectif = {id_objectif.get('id', 'No ID')}")
                else:
                    print(f"  ✗ id_objectif not expanded: {type(id_objectif)} (value: {id_objectif})")
            else:
                print(f"  ✗ id_indicateur_effet not expanded: {type(id_indicateur_effet)} (value: {id_indicateur_effet})")
        else:
            print("✗ No objects found")
    except Exception as e:
        print(f"✗ Nested expand failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    test_expand_functionality()