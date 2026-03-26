from rest_framework import serializers
from .models import starlink_ticket_but_intervention

class starlink_ticket_but_interventionSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_but_intervention
        fields = '__all__'

class Insertstarlink_ticket_but_interventionSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_but_intervention
        fields = "__all__"