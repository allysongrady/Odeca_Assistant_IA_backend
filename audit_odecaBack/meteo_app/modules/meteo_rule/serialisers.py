"""
Author: Franssen <franssen@mediabox.bi>
description: Serializers for meteo_rule
Date: 2026-02-16
"""
from rest_framework import serializers
from meteo_app.modules.indicateur.models import MeteoIndicator
from .models import MeteoRule


class MeteoRuleSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture avec détails de l'indicateur"""
    indicator_details = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoRule
        fields = "__all__"
    
    def get_indicator_details(self, obj):
        """Retourne les détails de l'indicateur"""
        if obj.indicator:
            return {
                'id': obj.indicator.id,
                'code': obj.indicator.code,
                'label': obj.indicator.label,
                'unit': getattr(obj.indicator, 'unit', None)
            }
        return None


class InsertMeteoRuleSerializer(serializers.ModelSerializer):
    """Serializer pour la création/modification"""
    indicator = serializers.PrimaryKeyRelatedField(
        queryset=MeteoIndicator.objects.all(),
        required=False,
        allow_null=True
    )

    class Meta:
        model = MeteoRule
        fields = "__all__"
        read_only_fields = ["id", "created_at"]
    
    def validate(self, data):
        """Validation personnalisée"""
        # Vérifier que vigilance_threshold < alert_threshold si les deux sont définis
        vigilance = data.get('vigilance_threshold')
        alert = data.get('alert_threshold')
        
        if vigilance is not None and alert is not None:
            if vigilance >= alert:
                raise serializers.ValidationError({
                    'vigilance_threshold': 'Le seuil de vigilance doit être inférieur au seuil d\'alerte'
                })
        
        # Vérifier que weight est positif
        weight = data.get('weight')
        if weight is not None and weight <= 0:
            raise serializers.ValidationError({
                'weight': 'Le poids doit être supérieur à 0'
            })
        
        return data
