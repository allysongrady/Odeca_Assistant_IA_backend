"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_status_action table
"""
from rest_framework import serializers
from .models import MeteoStatusAction


class MeteoStatusActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoStatusAction
        fields = ['id', 'label', 'created_at']


class InsertMeteoStatusActionSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoStatusAction
        fields = ['label']


class MeteoStatusActionSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoStatusAction
        fields = ['id', 'label']