from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkCanaux
from ..starlink_type_canal.serialisers import I_starlink_type_canalSerializer


class I_StarlinkCanauxSerializer(FlexFieldsModelSerializer):
    """Serializer pour l'écriture des canaux Starlink"""
    class Meta:
        model = StarlinkCanaux
        fields = '__all__'

class StarlinkCanauxSerializer(FlexFieldsModelSerializer):
    """Serializer pour l'écriture des canaux Starlink"""
    type_canal_id= I_starlink_type_canalSerializer(read_only=True)
    class Meta:
        model = StarlinkCanaux
        fields = '__all__'
