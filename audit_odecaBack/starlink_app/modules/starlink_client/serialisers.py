from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import StarlinkClient
from ..starlink_type_client.serialisers import J_StarlinkTypeClientSerializer

class J_StarlinkClientSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkClient
        fields = '__all__'
        expandable_fields = {
            'type_client': J_StarlinkTypeClientSerializer
        }

class I_StarlinkClientSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StarlinkClient
        fields = '__all__'