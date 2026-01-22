from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkTypeClient

class StarlinkTypeClientSerializer(FlexFieldsModelSerializer):
    # Champ calculé pour compter les clients de ce type
    clients_count = serializers.SerializerMethodField()
    
    class Meta:
        model = StarlinkTypeClient
        fields = ['id', 'description', 'clients_count']
        read_only_fields = ['id']
        expandable_fields = {
            'clients': ('starlink_app.modules.starlink_client.serialisers.StarlinkClientSerializer', {
                'source': 'starlinkclient_set',
                'many': True
            })
        }
    
    def get_clients_count(self, obj):
        """Retourne le nombre de clients pour ce type"""
        return obj.starlinkclient_set.count() if hasattr(obj, 'starlinkclient_set') else 0