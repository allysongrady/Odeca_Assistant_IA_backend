"""
Serializers pour les réponses du dashboard analytics
"""
from rest_framework import serializers


class KPIsSerializer(serializers.Serializer):
    """Serializer pour les KPIs globaux"""
    total_declarations = serializers.IntegerField()
    pending = serializers.IntegerField()
    in_progress = serializers.IntegerField()
    resolved = serializers.IntegerField()
    resolution_rate = serializers.FloatField()
    avg_response_time = serializers.CharField()


class TrendDataSerializer(serializers.Serializer):
    """Serializer pour les données de tendance"""
    categories = serializers.ListField(child=serializers.CharField())
    created = serializers.ListField(child=serializers.IntegerField())
    resolved = serializers.ListField(child=serializers.IntegerField())
    in_progress = serializers.ListField(child=serializers.IntegerField())


class StatusDistributionSerializer(serializers.Serializer):
    """Serializer pour la distribution des statuts"""
    pending = serializers.IntegerField()
    in_progress = serializers.IntegerField()
    resolved = serializers.IntegerField()


class AgentPerformanceSerializer(serializers.Serializer):
    """Serializer pour la performance d'un agent"""
    agent_name = serializers.CharField()
    tickets = serializers.IntegerField()
    percentage = serializers.FloatField()
    resolution_rate = serializers.FloatField()


class StarlinkAnalyticsSerializer(serializers.Serializer):
    """Serializer principal pour la réponse analytics complète"""
    kpis = KPIsSerializer()
    trend_7_days = TrendDataSerializer()
    status_distribution = StatusDistributionSerializer()
    agent_performance = AgentPerformanceSerializer(many=True)
