from rest_framework import serializers
from .models import starlink_ticket_impact_activite

class starlink_ticket_impact_activiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_impact_activite
        fields = '__all__'

class Insertstarlink_ticket_impact_activiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_impact_activite
        fields = "__all__"