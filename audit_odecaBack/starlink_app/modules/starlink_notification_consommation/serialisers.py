from rest_framework import serializers
from .models import starlink_notification_consommation

class starlink_notification_consommationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_notification_consommation
        fields = '__all__'

class Insertstarlink_notification_consommationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_notification_consommation
        fields = "__all__"