from rest_framework import serializers

from .models import StatutCommande


class StatutCommandeSerializer(serializers.ModelSerializer):
    class Meta:
        model = StatutCommande
        fields = "__all__"
