"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for meteo infrastructure module
Date: 2026-02-16
"""
from rest_framework import serializers

from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from meteo_app.modules.syst_provinces.models import syst_provinces
from meteo_app.modules.meteo_infrastructure.models import MeteoInfrastructure
from meteo_app.modules.meteo_infrastructure_type.models import MeteoInfrastructureType


class MeteoInfrastructureSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoInfrastructure
        fields = "__all__"
        depth = 1


class InsertMeteoInfrastructureSerializer(serializers.ModelSerializer):
    infrastructure_type_id = serializers.PrimaryKeyRelatedField(
        queryset=MeteoInfrastructureType.objects.all()
    )
    province_id = serializers.PrimaryKeyRelatedField(
        queryset=syst_provinces.objects.all(),
        required=False, allow_null=True
    )
    commune_id = serializers.PrimaryKeyRelatedField(
        queryset=syst_communes.objects.all(),
        required=False, allow_null=True
    )
    zone_id = serializers.PrimaryKeyRelatedField(
        queryset=syst_zones.objects.all(),
        required=False, allow_null=True
    )
    colline_id = serializers.PrimaryKeyRelatedField(
        queryset=syst_collines.objects.all(),
        required=False, allow_null=True
    )

    class Meta:
        model = MeteoInfrastructure
        fields = "__all__"
        read_only_fields = ["infrastructure_id", "created_at", "updated_at"]

    def validate_criticite(self, value):
        if value is not None and (value < 1 or value > 5):
            raise serializers.ValidationError("criticite doit être entre 1 et 5.")
        return value