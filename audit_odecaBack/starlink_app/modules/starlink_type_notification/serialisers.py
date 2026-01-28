from rest_framework import serializers
from .models import starlink_type_notification

class starlink_type_notificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_type_notification
        fields = '__all__'

class Insertstarlink_type_notificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_type_notification
        fields = "__all__"