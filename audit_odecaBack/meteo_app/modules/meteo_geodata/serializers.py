"""
    Author: franssen <franssen@mediabox.bi>
    description: Serializers pour les données géographiques météo
    Date: 2026-02-13
"""
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from rest_framework import serializers
from .models import MeteoGeoData


class MeteoGeoDataSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoGeoData
        fields = "__all__"


class InsertMeteoGeoDataSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoGeoData
        fields = "__all__"


class MeteoGeoDataSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées"""
    class Meta:
        model = MeteoGeoData
        fields = ['id_geodata', 'description', 'ref']
