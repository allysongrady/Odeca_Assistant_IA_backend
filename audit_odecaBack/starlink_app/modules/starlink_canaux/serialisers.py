from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkCanaux

class I_StarlinkCanauxSerializer(FlexFieldsModelSerializer):
    """Serializer pour l'écriture des canaux Starlink"""
    class Meta:
        model = StarlinkCanaux
        fields = '__all__'
