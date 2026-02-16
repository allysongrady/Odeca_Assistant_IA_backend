from rest_framework import serializers
from .models import meteo_ews_action_alert

class meteo_ews_action_alert_serializer(serializers.ModelSerializer):
    class Meta:
        model = meteo_ews_action_alert
        fields = ['id_action', 'desc_action', 'rule_id', 'created_at']
        read_only_fields = ['id_action', 'created_at']