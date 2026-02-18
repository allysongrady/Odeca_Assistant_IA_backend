"""
Author: Franssen <franssen@mediabox.bi>
description: Serializers for MeteoFieldRequest
Date: 2026-02-17
"""
from rest_framework import serializers
from .models import MeteoFieldRequest

from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
from localisation_app.modules.zones.models import syst_zones


class MeteoFieldRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoFieldRequest
        fields = "__all__"
        depth = 1


class InsertMeteoFieldRequestSerializer(serializers.ModelSerializer):
    actor_id = serializers.PrimaryKeyRelatedField(
        queryset=MeteoActeur.objects.all(),
        required=False,
        allow_null=True
    )
    meteo_indicator_measure_id = serializers.PrimaryKeyRelatedField(
        queryset=MeteoIndicatorMeasure.objects.all(),
        required=False,
        allow_null=True
    )
    zone_id = serializers.PrimaryKeyRelatedField(
        queryset=syst_zones.objects.all(),
        required=False,
        allow_null=True
    )

    formats = serializers.ListField(
        child=serializers.CharField(max_length=20),
        required=False
    )
    message = serializers.CharField(required=True, allow_blank=False)

    class Meta:
        model = MeteoFieldRequest
        fields = "__all__"
        read_only_fields = ["id", "created_at"]


class BulkMeteoFieldRequestSerializer(serializers.Serializer):
    actor_ids = serializers.ListField(
        child=serializers.IntegerField(min_value=1),
        allow_empty=False
    )
    meteo_indicator_measure_id = serializers.IntegerField(min_value=1)
    zone_id = serializers.IntegerField(min_value=1)
    formats = serializers.ListField(
        child=serializers.CharField(max_length=20),
        allow_empty=True,
        required=False
    )
    message = serializers.CharField(required=True, allow_blank=False)

    def validate_actor_ids(self, value):
        return sorted(list(set(value)))
