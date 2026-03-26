from rest_framework import serializers
from .models import starlink_ticket_type_probleme

class starlink_ticket_type_problemeSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_type_probleme
        fields = '__all__'

class Insertstarlink_ticket_type_problemeSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_ticket_type_probleme
        fields = "__all__"