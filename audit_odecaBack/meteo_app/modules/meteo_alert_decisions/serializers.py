"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for meteo_alert_decisions
Date: 2026-02-16
"""

from rest_framework import serializers
from .models import MeteoAlertDecision

from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_alert.models import MeteoAlert
from meteo_app.modules.status_action.models import MeteoStatusAction


class MeteoAlertDecisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoAlertDecision
        fields = "__all__"
        depth = 1


class InsertMeteoAlertDecisionSerializer(serializers.ModelSerializer):
    acteur_id = serializers.PrimaryKeyRelatedField(queryset=MeteoActeur.objects.all())
    alert_id = serializers.PrimaryKeyRelatedField(queryset=MeteoAlert.objects.all())
    meteo_status_action_id = serializers.PrimaryKeyRelatedField(queryset=MeteoStatusAction.objects.all())

    class Meta:
        model = MeteoAlertDecision
        fields = "__all__"
        read_only_fields = ["id", "created_at"]


class BulkMeteoAlertDecisionSerializer(serializers.Serializer):
    acteur_id = serializers.ListField(
        child=serializers.IntegerField(min_value=1),
        required=False,
        allow_empty=True
    )
    user_id = serializers.IntegerField(required=False, allow_null=True)
    alert_id = serializers.IntegerField(min_value=1)
    meteo_status_action_id = serializers.IntegerField(min_value=1)
    comment = serializers.CharField()

    def validate(self, attrs):
        action_id = attrs.get("meteo_status_action_id")
        acteur_ids = attrs.get("acteur_id", [])
        user_id = attrs.get("user_id", None)

        if action_id == 4:
            if not acteur_ids:
                raise serializers.ValidationError({"acteur_id": "Obligatoire quand meteo_status_action_id == 4."})
            attrs["user_id"] = None  # force null
            attrs["acteur_id"] = sorted(list(set(acteur_ids)))
        else:
            if not user_id:
                raise serializers.ValidationError({"user_id": "Obligatoire quand meteo_status_action_id != 4."})
            attrs["acteur_id"] = []  # force vide
        return attrs