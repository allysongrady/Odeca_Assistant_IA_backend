from rest_framework import serializers
from .models import MeteoObservationPriorityNeeds


class MeteoObservationPriorityNeedsSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoObservationPriorityNeeds
        fields = ["id", "indicator_measure_id", "priority_needs_id", "created_at"]
        read_only_fields = ["id", "created_at"]


class InsertMeteoObservationPriorityNeedsSerializer(serializers.ModelSerializer):
    """
    Serializer d'insertion (si tu veux exposer un endpoint POST plus tard).
    """
    class Meta:
        model = MeteoObservationPriorityNeeds
        fields = ["indicator_measure_id", "priority_needs_id"]

    def validate(self, attrs):
        if not attrs.get("indicator_measure_id"):
            raise serializers.ValidationError({"indicator_measure_id": "Champ obligatoire"})
        if not attrs.get("priority_needs_id"):
            raise serializers.ValidationError({"priority_needs_id": "Champ obligatoire"})
        return attrs
