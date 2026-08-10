from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import bailleur
from ..type_bailleur.serialisers import J_type_bailleurSerializer


class J_bailleurSerializer(FlexFieldsModelSerializer):
    type_bailleur_id = serializers.PrimaryKeyRelatedField(read_only=True)


    class Meta:
        model = bailleur
        fields = '__all__'
        expandable_fields = {
            'type_bailleur_id': J_type_bailleurSerializer,
        
        }

class I_bailleurSerializer(serializers.ModelSerializer):
    class Meta:
        model = bailleur
        fields = '__all__'
