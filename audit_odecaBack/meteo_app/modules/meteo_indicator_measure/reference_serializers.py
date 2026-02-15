"""
    Author: Generated
    description: Serializers pour les tables de référence
    Date: 2026-02-15
"""
from rest_framework import serializers
from .reference_models import SystProvince, SystCommune, SystZone, SystColline


class SystProvinceSerializer(serializers.ModelSerializer):
    """Serializer pour les provinces"""
    
    class Meta:
        model = SystProvince
        fields = ['province_id', 'province_name', 'province_latitude', 'province_longitude', 'objectif']


class SystCommuneSerializer(serializers.ModelSerializer):
    """Serializer pour les communes"""
    
    class Meta:
        model = SystCommune
        fields = ['commune_id', 'commune_name', 'province_id', 'commune_latitude', 'commune_longitude', 'polygon']


class SystZoneSerializer(serializers.ModelSerializer):
    """Serializer pour les zones"""
    
    class Meta:
        model = SystZone
        fields = ['zone_id', 'zone_name', 'commune_id', 'latitude', 'longitude']


class SystCollineSerializer(serializers.ModelSerializer):
    """Serializer pour les collines"""
    
    class Meta:
        model = SystColline
        fields = ['colline_id', 'colline_name', 'zone_id', 'latitude', 'longitude']
