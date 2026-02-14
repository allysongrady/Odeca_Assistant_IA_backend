from rest_framework import serializers
from .models import ews_rule
from meteo_app.modules.ews_parameter.models import ews_parameter
from meteo_app.modules.ews_severity.models import ews_severity
from meteo_app.modules.syst_provinces.models import syst_provinces
from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo


"""Serializer pour les paramètres"""
class EwsParameterNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = ews_parameter
        fields = ['parameter_id', 'code', 'label', 'unit', 'description']


class EwsSeverityNestedSerializer(serializers.ModelSerializer):
    """Serializer pour la sévérité"""
    class Meta:
        model = ews_severity
        fields = ['severity_id', 'code', 'label', 'color']


class SystProvincesNestedSerializer(serializers.ModelSerializer):
    """Serializer pour les provinces"""
    class Meta:
        model = syst_provinces
        fields = ['PROVINCE_ID', 'PROVINCE_NAME', 'OBJECTIF', 'PROVINCE_LATITUDE', 'PROVINCE_LONGITUDE']


"""Serializer pour les stations météo"""
class MeteoWeatherStationNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoWeatherStationMeteo
        fields = [
            'id', 'station_id', 'nom', 'description', 'latitude', 'longitude',
            'persone_nom', 'personne_prenom', 'personne_email', 'personne_tel'
        ]


"""Serializer complet avec objets nested"""
class EwsRuleSerializer(serializers.ModelSerializer):
    parameter_id = EwsParameterNestedSerializer(read_only=True)
    severity_id = EwsSeverityNestedSerializer(read_only=True)
    province_id = SystProvincesNestedSerializer(read_only=True)
    station = MeteoWeatherStationNestedSerializer(read_only=True)

    class Meta:
        model = ews_rule
        fields = "__all__"


"""Serializer pour l'insertion"""
class InsertEwsRuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = ews_rule
        fields = "__all__"


"""Serializer résumé pour les listes"""
class EwsRuleSummarySerializer(serializers.ModelSerializer):
    parameter_label = serializers.CharField(source='parameter_id.label', read_only=True)
    severity_label = serializers.CharField(source='severity_id.label', read_only=True)
    severity_color = serializers.CharField(source='severity_id.color', read_only=True)
    province_name = serializers.CharField(source='province_id.PROVINCE_NAME', read_only=True)

    class Meta:
        model = ews_rule
        fields = "__all__"
