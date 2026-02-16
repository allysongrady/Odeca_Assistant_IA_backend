"""
Author: franssen <franssen@mediabox.bi>
description: Serializers for MeteoTypeActeur
Date: 2026-02-16
"""

from rest_framework import serializers
from .models import MeteoActeur

class MeteoActeurSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoActeur
        fields = "__all__"
        depth = 1


class InsertMeteoActeurSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoActeur
        fields = "__all__"
        read_only_fields = ["acteur_id", "created_at"]