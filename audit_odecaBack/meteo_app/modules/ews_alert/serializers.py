# serializers.py
from rest_framework import serializers
from .models import ews_alert
from meteo_app.modules.ews_rule.models import ews_rule
from meteo_app.modules.ews_severity.models import ews_severity
from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo


class EwsAlertReadSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture avec détails des relations"""
    rule_label = serializers.CharField(source='rule_id.__str__', read_only=True)
    station_nom = serializers.CharField(source='station_id.nom', read_only=True)
    severity_label = serializers.CharField(source='severity_id.label', read_only=True)
    severity_color = serializers.CharField(source='severity_id.color', read_only=True)
    
    class Meta:
        model = ews_alert
        fields = '__all__'


class EwsAlertWriteSerializer(serializers.ModelSerializer):
    """Serializer pour l'écriture (création/modification)"""
    
    class Meta:
        model = ews_alert
        fields = '__all__'