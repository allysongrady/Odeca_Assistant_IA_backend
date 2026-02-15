"""
Django REST Framework serializers for the alert system
Simplified for Mediabox automatic surveillance
"""
from rest_framework import serializers
from .models import (
    RiskAssessment, AlertDecision, AlertDiffusion,
    FeedbackEvent, SurveillanceStatus, AlertRecipient
)



class RiskAssessmentSerializer(serializers.ModelSerializer):
    """Serializer for risk assessments"""
    class Meta:
        model = RiskAssessment
        fields = '__all__'


class AlertDecisionSerializer(serializers.ModelSerializer):
    """Serializer for alert decisions"""
    zone_id = serializers.CharField(source='assessment.zone_id', read_only=True)
    zone_name = serializers.CharField(source='assessment.zone_name', read_only=True)
    risk_level = serializers.CharField(source='assessment.level', read_only=True)
    risk_score = serializers.FloatField(source='assessment.score', read_only=True)
    
    class Meta:
        model = AlertDecision
        fields = '__all__'


class AlertDiffusionSerializer(serializers.ModelSerializer):
    """Serializer for alert diffusions"""
    zone_id = serializers.CharField(source='decision.assessment.zone_id', read_only=True)
    message = serializers.CharField(source='decision.message_fr', read_only=True)
    alert_level = serializers.CharField(source='decision.alert_level', read_only=True)
    risk_level = serializers.CharField(source='decision.assessment.level', read_only=True)
    risk_score = serializers.FloatField(source='decision.assessment.score', read_only=True)
    
    class Meta:
        model = AlertDiffusion
        fields = '__all__'


class FeedbackEventSerializer(serializers.ModelSerializer):
    """Serializer for feedback events"""
    class Meta:
        model = FeedbackEvent
        fields = '__all__'


class SurveillanceStatusSerializer(serializers.ModelSerializer):
    """Serializer for surveillance status"""
    class Meta:
        model = SurveillanceStatus
        fields = '__all__'


class AlertRecipientSerializer(serializers.ModelSerializer):
    """Serializer for alert recipients"""
    class Meta:
        model = AlertRecipient
        fields = '__all__'


class ZoneDataInputSerializer(serializers.Serializer):
    """Serializer for zone data input to analysis"""
    zone_id = serializers.CharField()
    pluie_mm_24h = serializers.FloatField()
    niveau_riviere_m = serializers.FloatField()
    pente_moyenne = serializers.FloatField(default=5.0)
    population = serializers.IntegerField(default=30000)
    infrastructures_critiques = serializers.IntegerField(default=10)
    incidents_historiques = serializers.IntegerField(default=3)


class AnalysisResultSerializer(serializers.Serializer):
    """Serializer for analysis results"""
    zone_id = serializers.CharField()
    score = serializers.FloatField()
    level = serializers.CharField()
    explanation = serializers.CharField()
    alert_level = serializers.CharField()
    should_alert = serializers.BooleanField()
    message_fr = serializers.CharField()
