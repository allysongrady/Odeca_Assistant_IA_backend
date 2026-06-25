from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import project
from ..bailleur.serialisers import J_bailleurSerializer
from ..site_status.serialisers import J_site_statusSerializer

class J_projectSerializer(FlexFieldsModelSerializer):
    bailleur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)


    class Meta:
        model = project
        fields = '__all__'
        expandable_fields = {
            'bailleur_id': J_bailleurSerializer,
            'statut_id': J_site_statusSerializer,
        
        }

class I_projectSerializer(serializers.ModelSerializer):
    class Meta:
        model = project
        fields = '__all__'
