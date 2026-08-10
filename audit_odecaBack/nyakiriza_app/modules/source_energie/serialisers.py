from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import source_energie

class J_source_energieSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    class Meta:
        model = source_energie
        fields = '__all__'

class I_source_energieSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = source_energie
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
