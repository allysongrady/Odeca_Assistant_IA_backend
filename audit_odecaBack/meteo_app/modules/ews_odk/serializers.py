from rest_framework import serializers
from .models import MeteoJsonObservation

class MeteoJsonObservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoJsonObservation
        fields = "__all__"
        read_only_fields = ("id_json", "date_insertion")

    def validate(self, attrs):
        j = attrs.get("json")
        jm = attrs.get("json_meteo")

        # ✅ autoriser uniquement l'un des deux
        if (j and jm) or (not j and not jm):
            raise serializers.ValidationError(
                "Fournir soit 'json' soit 'json_meteo', mais pas les deux."
            )

        return attrs
