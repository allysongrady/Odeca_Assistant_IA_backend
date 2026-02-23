"""
Author: Franssen <franssen@mediabox.bi>
description: Serializers for MeteoNotifActeurDecision
Date: 2026-02-17
"""
from rest_framework import serializers
from .models import MeteoNotifActeurDecision

from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_diffusion_canal.models import MeteoDiffusionCanal
from localisation_app.modules.zones.models import syst_zones
from meteo_app.modules.meteo_alert_decisions.models import MeteoAlertDecision


class MeteoNotifActeurDecisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoNotifActeurDecision
        fields = "__all__"
        depth = 1


class InsertMeteoNotifActeurDecisionSerializer(serializers.ModelSerializer):
    alert_id = serializers.PrimaryKeyRelatedField(queryset=MeteoAlertDecision.objects.all())
    zone_id = serializers.PrimaryKeyRelatedField(queryset=syst_zones.objects.all(), required=False, allow_null=True)
    acteur_id = serializers.PrimaryKeyRelatedField(queryset=MeteoActeur.objects.all(), required=False, allow_null=True)
    canal_id = serializers.PrimaryKeyRelatedField(queryset=MeteoDiffusionCanal.objects.all(), required=False, allow_null=True)

    langage_code = serializers.CharField(required=True, allow_blank=False)
    is_pilier = serializers.IntegerField(required=False, default=0)
    comment = serializers.CharField(required=False, allow_blank=True, allow_null=True)

    class Meta:
        model = MeteoNotifActeurDecision
        fields = "__all__"
        read_only_fields = ["id", "created_at"]

    def validate_is_pilier(self, value):
        if value not in (0, 1, 2):
            raise serializers.ValidationError("is_pilier doit être 0, 1 ou 2.")
        return value
