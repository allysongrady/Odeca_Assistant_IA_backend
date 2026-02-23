
"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for meteo infrastructure (categorie) module
Date: 2026-02-16
"""

from rest_framework import serializers

from meteo_app.modules.meteo_infra_category.serializers import MeteoInfraCategorieSerializer
from .models import MeteoInfraCategorie
from .models import MeteoInfrastructureType

class MeteoInfrastructureTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoInfrastructureType
        fields = "__all__"
        expandable_fields = {
          'infra_categorie_id': MeteoInfraCategorieSerializer,
        }
        depth = 1


class InsertMeteoInfrastructureTypeSerializer(serializers.ModelSerializer):
    infra_categorie_id = serializers.PrimaryKeyRelatedField(
        queryset=MeteoInfraCategorie.objects.all()
    )

    class Meta:
        model = MeteoInfrastructureType
        fields = "__all__"
        read_only_fields = ["infrastructure_type_id", "created_at"]

