from rest_framework import serializers

from .models import entrepots


class EntrepotSerializer(serializers.ModelSerializer):
    class Meta:
        model = entrepots
        fields = "__all__"
        read_only_fields = ("entrepot_id", "created_at")
