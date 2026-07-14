from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkTypeDocument

class J_StarlinkTypeDocumentSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture avec relations"""
    class Meta:
        model = StarlinkTypeDocument
        fields = '__all__'

class I_StarlinkTypeDocumentSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    class Meta:
        model = StarlinkTypeDocument
        fields = '__all__'
        extra_kwargs = {
            'id': {'read_only': True},
        }
