from rest_framework import serializers
from .models import ews_rule
from meteo_app.modules.ews_parameter.models import ews_parameter
from meteo_app.modules.ews_severity.models import ews_severity
from localisation_app.modules.provinces.models import syst_provinces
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

    def create(self, validated_data):
        from meteo_app.modules.meteo_ews_action_alert.models import meteo_ews_action_alert
        
        # Extraire les actions du payload
        actions_data = validated_data.pop('actions', [])
        
        # Créer la règle EWS
        rule_instance = ews_rule.objects.create(**validated_data)
        
        # Créer les actions si le tableau existe et n'est pas vide
        if actions_data and len(actions_data) > 0:
            actions_to_create = [
                meteo_ews_action_alert(desc_action=desc_action, rule_id=rule_instance)
                for desc_action in actions_data
            ]
            meteo_ews_action_alert.objects.bulk_create(actions_to_create)
        
        return rule_instance

    def update(self, instance, validated_data):
        from meteo_app.modules.meteo_ews_action_alert.models import meteo_ews_action_alert
        
        # Extraire les actions
        actions_data = validated_data.pop('actions', None)
        
        # Mettre à jour la règle
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Si des actions sont fournies, remplacer les anciennes
        if actions_data is not None:
            # Supprimer les anciennes actions
            instance.actions.all().delete()
            
            # Créer les nouvelles actions
            if len(actions_data) > 0:
                actions_to_create = [
                    meteo_ews_action_alert(desc_action=desc_action, rule_id=instance)
                    for desc_action in actions_data
                ]
                meteo_ews_action_alert.objects.bulk_create(actions_to_create)
        
        return instance




"""Serializer résumé pour les listes"""
class EwsRuleSummarySerializer(serializers.ModelSerializer):
    parameter_label = serializers.CharField(source='parameter_id.label', read_only=True)
    severity_label = serializers.CharField(source='severity_id.label', read_only=True)
    severity_color = serializers.CharField(source='severity_id.color', read_only=True)
    province_name = serializers.CharField(source='province_id.PROVINCE_NAME', read_only=True)

    class Meta:
        model = ews_rule
        fields = "__all__"
