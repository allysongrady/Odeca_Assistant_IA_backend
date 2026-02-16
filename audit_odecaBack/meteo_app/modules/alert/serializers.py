"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_alert table
"""
from rest_framework import serializers
from meteo_app.modules.alert.models import MeteoAlert


class MeteoAlertSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture avec détails de la mesure"""
    indicator_measure_details = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoAlert
        fields = '__all__'
    
    def get_indicator_measure_details(self, obj):
        """Retourne les détails de la mesure si expand=meteo_indicator_measure_id"""
        expand = self.context.get('request', None)
        if expand and 'meteo_indicator_measure_id' in expand.query_params.get('expand', ''):
            if obj.meteo_indicator_measure_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT id, measured_at, rain1hmm, rain3hmm, quality FROM meteo.meteo_indicator_measure WHERE id = %s',
                        [obj.meteo_indicator_measure_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {
                            'id': row[0],
                            'measured_at': row[1],
                            'rain1hmm': row[2],
                            'rain3hmm': row[3],
                            'quality': row[4]
                        }
        return None


class InsertMeteoAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoAlert
        fields = ['code', 'label', 'description', 'meteo_indicator_measure_id']
