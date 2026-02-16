"""
    Author: Generated
    description: Serializers pour l'historique des alertes météo
    Date: 2026-02-16
"""
from rest_framework import serializers
from .models import MeteoAlertHistory


class MeteoAlertHistorySerializer(serializers.ModelSerializer):
    """Serializer pour la lecture de l'historique des alertes avec expand"""
    
    # Champs expand
    province = serializers.SerializerMethodField()
    commune = serializers.SerializerMethodField()
    zone = serializers.SerializerMethodField()
    colline = serializers.SerializerMethodField()
    admin = serializers.SerializerMethodField()
    alert = serializers.SerializerMethodField()
    meteo_status_action = serializers.SerializerMethodField()
    indicator_type_source = serializers.SerializerMethodField()
    indicator_measure = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoAlertHistory
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def get_province(self, obj):
        """Retourne les détails de la province si expand=province_id"""
        expand = self.context.get('request', None)
        if expand and 'province_id' in expand.query_params.get('expand', ''):
            if obj.province_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT "PROVINCE_ID", "PROVINCE_NAME" FROM public.syst_provinces WHERE "PROVINCE_ID" = %s',
                        [obj.province_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {'PROVINCE_ID': row[0], 'PROVINCE_NAME': row[1]}
        return None
    
    def get_commune(self, obj):
        """Retourne les détails de la commune si expand=commune_id"""
        expand = self.context.get('request', None)
        if expand and 'commune_id' in expand.query_params.get('expand', ''):
            if obj.commune_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT "COMMUNE_ID", "COMMUNE_NAME" FROM public.syst_communes WHERE "COMMUNE_ID" = %s',
                        [obj.commune_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {'COMMUNE_ID': row[0], 'COMMUNE_NAME': row[1]}
        return None
    
    def get_zone(self, obj):
        """Retourne les détails de la zone si expand=zone_id"""
        expand = self.context.get('request', None)
        if expand and 'zone_id' in expand.query_params.get('expand', ''):
            if obj.zone_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT "ZONE_ID", "ZONE_NAME" FROM public.syst_zones WHERE "ZONE_ID" = %s',
                        [obj.zone_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {'ZONE_ID': row[0], 'ZONE_NAME': row[1]}
        return None
    
    def get_colline(self, obj):
        """Retourne les détails de la colline si expand=colline_id"""
        expand = self.context.get('request', None)
        if expand and 'colline_id' in expand.query_params.get('expand', ''):
            if obj.colline_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT "COLLINE_ID", "COLLINE_NAME" FROM public.syst_collines WHERE "COLLINE_ID" = %s',
                        [obj.colline_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {'COLLINE_ID': row[0], 'COLLINE_NAME': row[1]}
        return None
    
    def get_admin(self, obj):
        """Retourne les détails de l'admin si expand=admin_id"""
        expand = self.context.get('request', None)
        if expand and 'admin_id' in expand.query_params.get('expand', ''):
            if obj.admin_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT admin_id, log_in, prenom, telephone FROM public.admin_user WHERE admin_id = %s',
                        [obj.admin_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {
                            'admin_id': row[0],
                            'log_in': row[1],
                            'prenom': row[2],
                            'telephone': row[3]
                        }
        return None
    
    def get_alert(self, obj):
        """Retourne les détails de l'alerte si expand=alert_id"""
        expand = self.context.get('request', None)
        if expand and 'alert_id' in expand.query_params.get('expand', ''):
            if obj.alert_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT id, code, label FROM meteo.meteo_alert WHERE id = %s',
                        [obj.alert_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {'id': row[0], 'code': row[1], 'label': row[2]}
        return None
    
    def get_meteo_status_action(self, obj):
        """Retourne les détails du statut si expand=meteo_status_action_id"""
        expand = self.context.get('request', None)
        if expand and 'meteo_status_action_id' in expand.query_params.get('expand', ''):
            if obj.meteo_status_action_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT id, label FROM meteo.meteo_status_action WHERE id = %s',
                        [obj.meteo_status_action_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {'id': row[0], 'label': row[1]}
        return None
    
    def get_indicator_type_source(self, obj):
        """Retourne les détails du type de source si expand=indicator_type_source_id"""
        expand = self.context.get('request', None)
        if expand and 'indicator_type_source_id' in expand.query_params.get('expand', ''):
            if obj.indicator_type_source_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT id, label FROM meteo.meteo_indicator_type_source WHERE id = %s',
                        [obj.indicator_type_source_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {'id': row[0], 'label': row[1]}
        return None
    
    def get_indicator_measure(self, obj):
        """Retourne les détails de la mesure si expand=indicator_measure_id"""
        expand = self.context.get('request', None)
        if expand and 'indicator_measure_id' in expand.query_params.get('expand', ''):
            if obj.indicator_measure_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT id, measured_at, rain1hmm, rain3hmm FROM meteo.meteo_indicator_measure WHERE id = %s',
                        [obj.indicator_measure_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {
                            'id': row[0],
                            'measured_at': row[1],
                            'rain1hmm': row[2],
                            'rain3hmm': row[3]
                        }
        return None
    
    def to_representation(self, instance):
        """Supprimer les champs None des expand non demandés"""
        data = super().to_representation(instance)
        expand = self.context.get('request', None)
        expand_fields = []
        if expand:
            expand_param = expand.query_params.get('expand', '')
            if expand_param:
                expand_fields = [f.strip() for f in expand_param.split(',')]
        
        # Supprimer les champs expand qui ne sont pas demandés
        expand_map = {
            'province_id': 'province',
            'commune_id': 'commune',
            'zone_id': 'zone',
            'colline_id': 'colline',
            'admin_id': 'admin',
            'alert_id': 'alert',
            'meteo_status_action_id': 'meteo_status_action',
            'indicator_type_source_id': 'indicator_type_source',
            'indicator_measure_id': 'indicator_measure',
        }
        
        for field, key in expand_map.items():
            if field not in expand_fields:
                data.pop(key, None)
        
        return data


class InsertMeteoAlertHistorySerializer(serializers.ModelSerializer):
    """Serializer pour la création et modification de l'historique"""
    
    class Meta:
        model = MeteoAlertHistory
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def validate(self, data):
        """Validation personnalisée"""
        # Validation du level (requis)
        if not data.get('level'):
            raise serializers.ValidationError({
                'level': 'Le niveau d\'alerte est requis'
            })
        
        # Validation du meteo_status_action_id
        if data.get('meteo_status_action_id') is not None:
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT COUNT(*) FROM meteo.meteo_status_action WHERE id = %s',
                    [data['meteo_status_action_id']]
                )
                count = cursor.fetchone()[0]
                if count == 0:
                    raise serializers.ValidationError({
                        'meteo_status_action_id': f"Le statut d'action {data['meteo_status_action_id']} n'existe pas"
                    })
        
        # Validation de effective_to (doit être après effective_from)
        if data.get('effective_to') and data.get('effective_from'):
            if data['effective_to'] < data['effective_from']:
                raise serializers.ValidationError({
                    'effective_to': 'La date de fin doit être après la date de début'
                })
        
        return data


class MeteoAlertHistorySummarySerializer(serializers.ModelSerializer):
    """Serializer pour un résumé de l'historique"""
    
    class Meta:
        model = MeteoAlertHistory
        fields = [
            'id', 'indicator_measure_id', 'level', 'alert_id',
            'province_id', 'commune_id', 'effective_from', 'effective_to',
            'created_at'
        ]
