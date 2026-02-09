from rest_framework import serializers
from .models import vision_realisation_statut


class vision_realisation_statutSerializer(serializers.ModelSerializer):
    class Meta:
        model = vision_realisation_statut
        fields = "__all__"
