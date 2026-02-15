"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_indicator_type_source table
"""

from rest_framework import serializers
from .models import MeteoIndicatorTypeSource


class MeteoIndicatorTypeSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoIndicatorTypeSource
        fields = ['id', 'label', 'created_at']


class InsertMeteoIndicatorTypeSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoIndicatorTypeSource
        fields = ['label']


class MeteoIndicatorTypeSourceSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoIndicatorTypeSource
        fields = ['id', 'label']

