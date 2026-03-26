from rest_framework import serializers
from .models import starlink_ticket_verification_client

class starlink_ticket_verification_clientSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_verification_client
        fields = '__all__'

class Insertstarlink_ticket_verification_clientSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_verification_client
        fields = "__all__"