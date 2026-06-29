from rest_framework import serializers

from .models import MouvementStock


class MouvementStockSerializer(serializers.ModelSerializer):
    class Meta:
        model = MouvementStock
        fields = "__all__"
        read_only_fields = ("date_mouvement",)
