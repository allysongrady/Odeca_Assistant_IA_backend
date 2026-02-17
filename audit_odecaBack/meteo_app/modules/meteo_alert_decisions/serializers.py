"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for meteo_alert_decisions (CRUD simple)
Date: 2026-02-17
"""
from rest_framework import serializers

from .models import MeteoAlertDecision
from meteo_app.modules.meteo_acteur.models import MeteoActeur
from meteo_app.modules.meteo_alert.models import MeteoAlert
from meteo_app.modules.status_action.models import MeteoStatusAction
from gestionUtilisateur.modules.admin_user.models import admin_user_new


class MeteoAlertDecisionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoAlertDecision
        fields = "__all__"
        depth = 1


class InsertMeteoAlertDecisionSerializer(serializers.ModelSerializer):
    acteur_id = serializers.PrimaryKeyRelatedField(
        queryset=MeteoActeur.objects.all(),
        required=False,
        allow_null=True
    )
    user_id = serializers.PrimaryKeyRelatedField(
        queryset=admin_user_new.objects.all(),
        required=False,
        allow_null=True
    )
    alert_id = serializers.PrimaryKeyRelatedField(
        queryset=MeteoAlert.objects.all(),
        required=False,
        allow_null=True
    )
    meteo_status_action_id = serializers.PrimaryKeyRelatedField(
        queryset=MeteoStatusAction.objects.all(),
        required=False,
        allow_null=True
    )

    comment = serializers.CharField(required=True, allow_blank=False)

    class Meta:
        model = MeteoAlertDecision
        fields = "__all__"
        read_only_fields = ["id", "created_at"]