from rest_framework import serializers
from .models import MeteoJsonObservation

class MeteoJsonObservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoJsonObservation
        fields = "__all__"
        read_only_fields = ("id_json", "date_insertion")
