from rest_flex_fields import FlexFieldsModelSerializer
from rest_framework import serializers
from .models import starlink_notification_consommation
from ..starlink_client.serialisers import J_StarlinkClientSerializer

class starlink_notification_consommationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = starlink_notification_consommation
        fields = '__all__'
        expandable_fields = {
            'client_id': J_StarlinkClientSerializer,
        }

class Insertstarlink_notification_consommationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_notification_consommation
        fields = "__all__"