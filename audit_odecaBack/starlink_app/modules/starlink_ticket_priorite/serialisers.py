from rest_framework import serializers
from .models import starlink_ticket_priorite

class starlink_ticket_prioriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_priorite
        fields = '__all__'

class Insertstarlink_ticket_prioriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_priorite
        fields = "__all__"