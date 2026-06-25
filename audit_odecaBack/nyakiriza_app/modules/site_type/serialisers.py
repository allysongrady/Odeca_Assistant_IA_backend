from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import site_type

class J_site_typeSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    class Meta:
        model = site_type
        fields = '__all__'

class I_site_typeSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = site_type
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
