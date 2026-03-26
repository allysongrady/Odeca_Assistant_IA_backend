from rest_framework import serializers
from .models import starlink_ticket_incident_nature

class starlink_ticket_incident_natureSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_incident_nature
        fields = '__all__'

class Insertstarlink_ticket_incident_natureSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_incident_nature
        fields = "__all__"