from rest_framework import serializers
from .models import *
from meteo_app.modules.ews_parameter.serialisers import ews_parameter_serializer
from meteo_app.modules.ews_severity.serialisers import ews_severity_serializer
from meteo_app.modules.syst_provinces.serialisers import syst_provinces_serializer
from meteo_app.modules.meteo_weather_stationmeteo.serializers import InsertMeteoWeatherStationSerializer
from meteo_app.modules.meteo_ews_action_alert.serializers import meteo_ews_action_alert_serializer

class ews_rule_read_serializer(serializers.ModelSerializer):
    parameter_id = ews_parameter_serializer(read_only=True)
    severity_id = ews_severity_serializer(read_only=True)
    province_id = syst_provinces_serializer(read_only=True)
    station = InsertMeteoWeatherStationSerializer(read_only=True)
    actions = meteo_ews_action_alert_serializer(many=True, read_only=True)  # ← AJOUTÉ

    class Meta:
        model = ews_rule
        fields = "__all__"


class insert_ews_rule_write_serializer(serializers.ModelSerializer):
    actions = serializers.ListField(
        child=serializers.CharField(),
        write_only=True,
        required=False,
        allow_empty=True
    )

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

