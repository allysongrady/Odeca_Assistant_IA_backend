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
    """
    Body attendu:
    {
      "acteur_id": [1,2,3],
      "alert_id": 1,
      "meteo_status_action_id": 1,
      "comment": "test"
    }
    """
    acteur_id = serializers.ListField(
        child=serializers.IntegerField(min_value=1),
        allow_empty=False
    )
    alert_id = serializers.IntegerField(min_value=1)
    meteo_status_action_id = serializers.IntegerField(min_value=1)
    comment = serializers.CharField()

    def validate_acteur_id(self, value):
        # dédoublonner
        return sorted(list(set(value)))