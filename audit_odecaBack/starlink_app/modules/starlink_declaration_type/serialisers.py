from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationType
from ..starlink_declaration_service.serialisers import J_StarlinkDeclarationServiceSerializer

class J_StarlinkDeclarationTypeSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    service_id = J_StarlinkDeclarationServiceSerializer(read_only=True)

    class Meta:
        model = StarlinkDeclarationType
        fields = '__all__'
        expandable_fields = {
            'service_id': J_StarlinkDeclarationServiceSerializer,
        }

class I_StarlinkDeclarationTypeSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkDeclarationType
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
