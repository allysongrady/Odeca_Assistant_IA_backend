"""
    Author: Generated
    description: Serializers pour les résultats des règles météo
    Date: 2026-02-15
"""
from rest_framework import serializers
from .rule_models import MeteoRuleResult


class MeteoRuleResultSerializer(serializers.ModelSerializer):
    """Serializer pour les résultats des règles"""
    
    class Meta:
        model = MeteoRuleResult
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
