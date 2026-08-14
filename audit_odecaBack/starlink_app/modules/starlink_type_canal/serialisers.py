from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import starlink_type_canal

class I_starlink_type_canalSerializer(FlexFieldsModelSerializer):
    """Serializer pour l'écriture des canaux Starlink"""
    class Meta:
        model = starlink_type_canal
        fields = '__all__'
