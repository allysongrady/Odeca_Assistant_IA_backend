"""
    Author: franssen <franssen@mediabox.bi>
    description: Table des stations météo
    Date: 2026-02-13
"""

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoStation


class MeteoStationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoStation
        fields = "__all__"


class InsertMeteoStationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoStation
        fields = "__all__"


class MeteoStationSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées des stations"""
    class Meta:
        model = MeteoStation
        fields = [
            'id', 'name', 'location', 'latitude', 
            'longitude', 'altitude', 'is_active', 'installation_date'
        ]