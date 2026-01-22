from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkTypeClient

class StarlinkTypeClientSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkTypeClient
        fields = ['id', 'description']
        read_only_fields = ['id']