from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkDeclarationStatut

class J_StarlinkDeclarationStatutSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    class Meta:
        model = StarlinkDeclarationStatut
        fields = '__all__'

class I_StarlinkDeclarationStatutSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkDeclarationStatut
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
