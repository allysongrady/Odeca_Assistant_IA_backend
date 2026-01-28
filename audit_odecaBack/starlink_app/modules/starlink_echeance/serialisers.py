from rest_framework import serializers
from .models import starlink_echeance

class Insertstarlink_echeanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_echeance
        fields = "__all__"