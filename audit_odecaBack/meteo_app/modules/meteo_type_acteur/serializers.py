"""
Author: franssen <franssen@mediabox.bi>
description: Models for MeteoTypeActeur
Date: 2026-02-16
"""

from rest_framework import serializers
from .models import MeteoTypeActeur


class MeteoTypeActeurSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoTypeActeur
        fields = "__all__"


class InsertMeteoTypeActeurSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoTypeActeur
        fields = "__all__"
        read_only_fields = ["type_acteur_id", "created_at"]