"""
    Author: franssen <franssen@mediabox.bi>
    description: Table parent : Qualité quotidienne des données météo
    Date: 2026-02-13
"""



from rest_flex_fields.serializers import FlexFieldsModelSerializer
from rest_framework import serializers
from .models import MeteoQualityDaily
from meteo_app.modules.meteo_station.serializers import MeteoStationSerializer
from meteo_app.modules.meteo_statut.serializers import MeteoStatutSerializer


class MeteoQualityDailySerializer(FlexFieldsModelSerializer):
    station = MeteoStationSerializer(read_only=True)
    statut = MeteoStatutSerializer(read_only=True)

    class Meta:
        model = MeteoQualityDaily
        fields = [
            'id', 'day_date', 'expected_slots', 'received_slots',
            'completeness_packets', 'completeness_fields', 'on_time_slots',
            'delayed_slots', 'critical_slots', 'avg_delay_minutes',
            'valid_measures', 'invalid_measures', 'precision_level',
            'quality_score', 'global_status', 'notes', 'computed_at',
            'station', 'statut'
        ]
        read_only_fields = ['id', 'computed_at', 'completeness_percentage', 'is_complete']


class InsertMeteoQualityDailySerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoQualityDaily
        fields = "__all__"
        read_only_fields = ['id', 'computed_at', 'completeness_percentage', 'is_complete']


class MeteoQualityDailySummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées avec statistiques"""
    class Meta:
        model = MeteoQualityDaily
        fields = [
            'id', 'station', 'statut', 'day_date', 'quality_score', 'global_status',
            'completeness_packets', 'valid_measures', 'invalid_measures',
            'precision_level', 'notes'
        ]
        expandable_fields = {
            'station': MeteoStationSerializer,
            'statut': MeteoStatutSerializer,
        }


class MeteoQualityDailyStatsSerializer(FlexFieldsModelSerializer):
    """Serializer pour les statistiques agrégées"""
    avg_quality_score = serializers.FloatField(read_only=True)
    avg_completeness = serializers.FloatField(read_only=True)
    total_stations = serializers.IntegerField(read_only=True)
    good_status_count = serializers.IntegerField(read_only=True)
    medium_status_count = serializers.IntegerField(read_only=True)
    bad_status_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = MeteoQualityDaily
        fields = [
            'avg_quality_score', 'avg_completeness', 'total_stations',
            'good_status_count', 'medium_status_count', 'bad_status_count'
        ]