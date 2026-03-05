from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationType

class J_StarlinkDeclarationTypeSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    class Meta:
        model = StarlinkDeclarationType
        fields = '__all__'

class I_StarlinkDeclarationTypeSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkDeclarationType
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
