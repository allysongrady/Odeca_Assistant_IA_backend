from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import type_bailleur

class J_type_bailleurSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    class Meta:
        model = type_bailleur
        fields = '__all__'

class I_type_bailleurSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = type_bailleur
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
