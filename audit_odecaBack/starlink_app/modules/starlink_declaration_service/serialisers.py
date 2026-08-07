from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationService

class J_StarlinkDeclarationServiceSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    class Meta:
        model = StarlinkDeclarationService
        fields = '__all__'

class I_StarlinkDeclarationServiceSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""

    class Meta:
        model = StarlinkDeclarationService
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
