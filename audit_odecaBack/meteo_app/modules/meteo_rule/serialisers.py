"""
Author: Franssen <franssen@mediabox.bi>
description: Serializers for meteo_rule
Date: 2026-02-16
"""
from rest_framework import serializers
from meteo_app.modules.indicateur.models import MeteoIndicator
from .models import MeteoRule


class MeteoRuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoRule
        fields = "__all__"
        depth = 1


class InsertMeteoRuleSerializer(serializers.ModelSerializer):
    indicator = serializers.PrimaryKeyRelatedField(
        queryset=MeteoIndicator.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = MeteoRule
        fields = "__all__"
        read_only_fields = ["id", "created_at"]