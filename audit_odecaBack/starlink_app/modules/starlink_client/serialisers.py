from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkClient
from ..starlink_type_client.serialisers import StarlinkTypeClientSerializer

class StarlinkClientSerializer(FlexFieldsModelSerializer):
    type_client_details = StarlinkTypeClientSerializer(source='type_client', read_only=True)
    
    class Meta:
        model = StarlinkClient
        fields = ['id', 'nom', 'type_client', 'type_client_details', 'telephone', 'email']
        read_only_fields = ['id']
        expandable_fields = {
            'type_client': (StarlinkTypeClientSerializer, {'source': 'type_client'}),
            'type_client_details': (StarlinkTypeClientSerializer, {'source': 'type_client'})
        }

class StarlinkClientCreateUpdateSerializer(FlexFieldsModelSerializer):
    """Serializer pour la création et mise à jour (sans les détails en lecture seule)"""
    
    class Meta:
        model = StarlinkClient
        fields = ['id', 'nom', 'type_client', 'telephone', 'email']
        read_only_fields = ['id']