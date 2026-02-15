"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_alert table
"""
from rest_framework import serializers
from audit_odecaBack.meteo_app.modules.alert.models import MeteoAlert


class MeteoAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoAlert
        fields = '__all__'


class InsertMeteoAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoAlert
        fields = ['code', 'label', 'description']