"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for meteo infrastructure (categorie) module
Date: 2026-02-16
"""
from rest_framework import serializers

from .models import MeteoInfraCategorie

class MeteoInfraCategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoInfraCategorie
        fields = "__all__"


class InsertMeteoInfraCategorieSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoInfraCategorie
        fields = "__all__"
        read_only_fields = ["infra_categorie_id", "created_at"]

