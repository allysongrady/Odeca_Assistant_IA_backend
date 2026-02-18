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


ALLOWED_FORMATS = {"VIDEO", "AUDIO", "PHOTO", "DRONE"}


class MeteoFieldRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoFieldRequest
        fields = "__all__"
        depth = 0


class InsertMeteoFieldRequestSerializer(serializers.ModelSerializer):
    # actor_id = serializers.PrimaryKeyRelatedField(
    #     queryset=MeteoActeur.objects.all(),
    #     required=False,
    #     allow_null=True
    # )
    actor_id = serializers.IntegerField(required=False, allow_null=True)
    meteo_indicator_measure_id = serializers.IntegerField(required=False, allow_null=True)
    # zone_id = serializers.IntegerField(required=False, allow_null=True)
    zone_id = serializers.IntegerField(required=False, allow_null=True, read_only=True)


    # meteo_indicator_measure_id = serializers.PrimaryKeyRelatedField(
    #     queryset=MeteoIndicatorMeasure.objects.all(),
    #     required=False,
    #     allow_null=True
    # )
    # zone_id = serializers.PrimaryKeyRelatedField(
    #     queryset=syst_zones.objects.all(),
    #     required=False,
    #     allow_null=True
    # )

    formats = serializers.ListField(
        child=serializers.CharField(max_length=20),
        required=False,
        allow_empty=True,
        allow_null=True
    )

    pilier = serializers.IntegerField(min_value=0, max_value=2, required=False, default=0)

    message = serializers.CharField(required=True, allow_blank=False)

    class Meta:
        model = MeteoFieldRequest
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

    def validate_formats(self, value):
        if value is None:
            return []
        normalized = []
        for f in value:
            if f is None:
                continue
            f2 = str(f).strip().upper()
            if not f2:
                continue
            if f2 not in ALLOWED_FORMATS:
                raise serializers.ValidationError(
                    f"Format invalide '{f}'. Valeurs autorisées: {sorted(ALLOWED_FORMATS)}"
                )
            normalized.append(f2)
        seen = set()
        out = []
        for x in normalized:
            if x not in seen:
                seen.add(x)
                out.append(x)
        return out


class BulkMeteoFieldRequestSerializer(serializers.Serializer):
    actor_ids = serializers.ListField(
        child=serializers.IntegerField(min_value=1),
        allow_empty=False
    )
    meteo_indicator_measure_id = serializers.IntegerField(min_value=1)
    # zone_id = serializers.IntegerField(min_value=1)

    pilier = serializers.IntegerField(min_value=0, max_value=2, required=False, default=0)

    formats = serializers.ListField(
        child=serializers.CharField(max_length=20),
        allow_empty=True,
        required=False,
        allow_null=True
    )
    message = serializers.CharField(required=True, allow_blank=False)

    def validate_actor_ids(self, value):
        return sorted(list(set(value)))

    def validate_formats(self, value):
        if value is None:
            return []
        normalized = []
        for f in value:
            if f is None:
                continue
            f2 = str(f).strip().upper()
            if not f2:
                continue
            if f2 not in ALLOWED_FORMATS:
                raise serializers.ValidationError(
                    f"Format invalide '{f}'. Valeurs autorisées: {sorted(ALLOWED_FORMATS)}"
                )
            normalized.append(f2)

        seen = set()
        out = []
        for x in normalized:
            if x not in seen:
                seen.add(x)
                out.append(x)
        return out