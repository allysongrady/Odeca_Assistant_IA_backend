from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkTypeClient

class J_StarlinkTypeClientSerializer(FlexFieldsModelSerializer):
    # Champ calculé pour compter les clients de ce type
    clients_count = serializers.SerializerMethodField()
    
    class Meta:
        model = StarlinkTypeClient
        fields = '__all__'
        expandable_fields = {
            'clients': ('starlink_app.modules.starlink_client.serialisers.J_StarlinkClientSerializer', {
                'source': 'starlinkclient_set',
                'many': True
            })
        }
    
    def get_clients_count(self, obj):
        """Retourne le nombre de clients pour ce type"""
        return obj.starlinkclient_set.count() if hasattr(obj, 'starlinkclient_set') else 0

class I_StarlinkTypeClientSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkTypeClient
        fields = '__all__'