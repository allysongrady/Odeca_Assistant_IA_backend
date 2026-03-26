from rest_framework import serializers
from .models import starlink_ticket_activite_impactee

class starlink_ticket_activite_impacteeSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_activite_impactee
        fields = '__all__'

class Insertstarlink_ticket_activite_impacteeSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_activite_impactee
        fields = "__all__"