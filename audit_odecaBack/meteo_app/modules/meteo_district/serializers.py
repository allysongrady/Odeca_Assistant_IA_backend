"""
    Author: franssen <franssen@mediabox.bi>
    description: Serializers pour les districts météo
    Date: 2026-02-13
"""
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from rest_framework import serializers
from .models import MeteoDistrict


class MeteoDistrictSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoDistrict
        fields = "__all__"


class InsertMeteoDistrictSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoDistrict
        fields = "__all__"


class MeteoDistrictSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées"""
    class Meta:
        model = MeteoDistrict
        fields = ['district_id', 'nom_district', 'adresse', 'nom_responsable', 'province_id']


class MeteoDistrictContactSerializer(FlexFieldsModelSerializer):
    """Serializer pour les informations de contact"""
    class Meta:
        model = MeteoDistrict
        fields = ['district_id', 'nom_district', 'nom_responsable', 'email', 'tel1', 'tel2']
