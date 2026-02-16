"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_alert table
"""
from rest_framework import serializers
from meteo_app.modules.alert.models import MeteoAlert


class MeteoAlertSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture avec détails de la mesure et expand support"""
    meteo_indicator_measure_id = serializers.SerializerMethodField()
    indicator_id = serializers.SerializerMethodField()
    province_id = serializers.SerializerMethodField()
    commune_id = serializers.SerializerMethodField()
    colline_id = serializers.SerializerMethodField()
    zone_id = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoAlert
        fields = '__all__'
    
    def _get_measure_data(self, obj):
        """Récupère les données de la mesure une seule fois"""
        if not hasattr(self, '_measure_cache'):
            self._measure_cache = {}
        
        if obj.id not in self._measure_cache:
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
                        self._measure_cache[obj.id] = {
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
                    else:
                        self._measure_cache[obj.id] = None
            else:
                self._measure_cache[obj.id] = None
        
        return self._measure_cache[obj.id]
    
    def get_meteo_indicator_measure_id(self, obj):
        """Retourne les détails de la mesure si expand=meteo_indicator_measure_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        # Si expand n'est pas demandé, retourner juste l'ID
        if 'meteo_indicator_measure_id' not in expand_param:
            return obj.meteo_indicator_measure_id
        
        # Si expand est demandé, retourner les détails complets
        measure_data = self._get_measure_data(obj)
        return measure_data if measure_data else obj.meteo_indicator_measure_id
    
    def get_indicator_id(self, obj):
        """Retourne l'indicator_id de la mesure si expand=indicator_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'indicator_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        indicator_id = measure_data.get('indicator_id')
        
        # Si on veut juste l'ID
        if expand_param == 'indicator_id':
            return indicator_id
        
        # Sinon, récupérer les détails de l'indicateur
        if indicator_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT id, code, label, unit FROM meteo.meteo_indicator WHERE id = %s',
                    [indicator_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'code': row[1],
                        'label': row[2],
                        'unit': row[3]
                    }
        return indicator_id
    
    def get_province_id(self, obj):
        """Retourne la province de la mesure si expand=province_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'province_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        province_id = measure_data.get('province_id')
        
        if province_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT "PROVINCE_ID", "PROVINCE_NAME" FROM public.syst_provinces WHERE "PROVINCE_ID" = %s',
                    [province_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'name': row[1]
                    }
        return province_id
    
    def get_commune_id(self, obj):
        """Retourne la commune de la mesure si expand=commune_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'commune_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        commune_id = measure_data.get('commune_id')
        
        if commune_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT "COMMUNE_ID", "COMMUNE_NAME" FROM public.syst_communes WHERE "COMMUNE_ID" = %s',
                    [commune_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'name': row[1]
                    }
        return commune_id
    
    def get_colline_id(self, obj):
        """Retourne la colline de la mesure si expand=colline_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'colline_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        colline_id = measure_data.get('colline_id')
        
        if colline_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT "COLLINE_ID", "COLLINE_NAME" FROM public.syst_collines WHERE "COLLINE_ID" = %s',
                    [colline_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'name': row[1]
                    }
        return colline_id
    
    def get_zone_id(self, obj):
        """Retourne la zone de la mesure si expand=zone_id"""
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        
        if 'zone_id' not in expand_param:
            return None
        
        measure_data = self._get_measure_data(obj)
        if not measure_data:
            return None
        
        zone_id = measure_data.get('zone_id')
        
        if zone_id:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT "ZONE_ID", "ZONE_NAME" FROM public.syst_zones WHERE "ZONE_ID" = %s',
                    [zone_id]
                )
                row = cursor.fetchone()
                if row:
                    return {
                        'id': row[0],
                        'name': row[1]
                    }
        return zone_id


class InsertMeteoAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoAlert
        fields = ['code', 'label', 'description', 'meteo_indicator_measure_id', 'statut']
        
    def validate_statut(self, value):
        """Valide que le statut est dans les valeurs acceptées"""
        if value not in [0, 1, 2]:
            raise serializers.ValidationError("Le statut doit être 0 (nouvelle), 1 (en cours) ou 2 (résolue)")
        return value
