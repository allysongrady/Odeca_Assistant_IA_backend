from rest_framework import serializers
from .models import starlink_ticket_type_demande_package

class starlink_ticket_type_demande_packageSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_type_demande_package
        fields = '__all__'

class Insertstarlink_ticket_type_demande_packageSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_type_demande_package
        fields = "__all__"