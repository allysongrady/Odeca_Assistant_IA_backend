
"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_indicator table
"""

from rest_framework import serializers
from .models import MeteoIndicator

class MeteoIndicatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoIndicator
        fields = ['id', 'code', 'label', 'unit', 'created_at']


class InsertMeteoIndicatorSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoIndicator
        fields = ['code', 'label', 'unit']


class MeteoIndicatorSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoIndicator
        fields = ['id', 'code', 'label', 'unit']