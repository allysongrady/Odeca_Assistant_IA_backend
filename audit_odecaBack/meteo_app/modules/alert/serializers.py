"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_alert table
"""
from rest_framework import serializers
from meteo_app.modules.alert.models import MeteoAlert


class MeteoAlertSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture avec détails de la mesure"""
    meteo_indicator_measure_id = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoAlert
        fields = '__all__'
    
    def get_meteo_indicator_measure_id(self, obj):
        """Retourne les détails de la mesure si expand=meteo_indicator_measure_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        # Si expand n'est pas demandé, retourner juste l'ID
        if 'meteo_indicator_measure_id' not in expand_param:
            return obj.meteo_indicator_measure_id
        
        # Si expand est demandé, retourner les détails
        if obj.meteo_indicator_measure_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    '''SELECT id, measured_at, rain1hmm, rain3hmm, quality, 
                       indicator_id, province_id, commune_id, colline_id, zone_id
                       FROM meteo.meteo_indicator_measure WHERE id = %s''',
                    [obj.meteo_indicator_measure_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'measured_at': row[1],
                        'rain1hmm': row[2],
                        'rain3hmm': row[3],
                        'quality': row[4],
                        'indicator_id': row[5],
                        'province_id': row[6],
                        'commune_id': row[7],
                        'colline_id': row[8],
                        'zone_id': row[9]
                    }
        return obj.meteo_indicator_measure_id


class InsertMeteoAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoAlert
        fields = ['code', 'label', 'description', 'meteo_indicator_measure_id', 'statut']
        
    def validate_statut(self, value):
        """Valide que le statut est dans les valeurs acceptées"""
        if value not in [0, 1, 2]:
            raise serializers.ValidationError("Le statut doit être 0 (nouvelle), 1 (en cours) ou 2 (résolue)")
        return value
