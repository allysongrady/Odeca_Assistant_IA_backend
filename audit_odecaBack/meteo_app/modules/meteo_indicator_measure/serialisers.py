"""
    Author: Generated
    description: Serializers pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
from rest_framework import serializers
from .models import MeteoIndicatorMeasure


class MeteoIndicatorMeasureSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture des mesures avec expand"""
    
    # Champs calculés
    alert_level = serializers.SerializerMethodField()
    has_media = serializers.SerializerMethodField()
    has_impact = serializers.SerializerMethodField()
    
    # Champs expand via SerializerMethodField
    province = serializers.SerializerMethodField()
    commune = serializers.SerializerMethodField()
    zone = serializers.SerializerMethodField()
    colline = serializers.SerializerMethodField()
    indicator = serializers.SerializerMethodField()
    indicator_type_source = serializers.SerializerMethodField()
    meteo_status_action = serializers.SerializerMethodField()
    admin = serializers.SerializerMethodField()
    priority_needs = serializers.SerializerMethodField()

    class Meta:
        model = MeteoIndicatorMeasure
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def get_alert_level(self, obj):
        """Calcule le niveau d'alerte"""
        try:
            from .services import MeteoMeasureService
            return MeteoMeasureService.determine_alert_level(obj)
        except:
            return None
    
    def get_has_media(self, obj):
        """Vérifie si la mesure a des médias"""
        return bool(obj.photo1 or obj.photo2 or obj.audionote or obj.videoclip)
    
    def get_has_impact(self, obj):
        """Vérifie si la mesure a un impact"""
        return bool(
            obj.householdsaffected or 
            obj.peopledisplaced or 
            obj.injured or 
            obj.deaths
        )
    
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
    
    def get_indicator(self, obj):
        """Retourne les détails de l'indicateur si expand=indicator_id"""
        expand = self.context.get('request', None)
        if expand and 'indicator_id' in expand.query_params.get('expand', ''):
            if obj.indicator_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT id, code, label FROM meteo.meteo_indicator WHERE id = %s',
                        [obj.indicator_id]
                    )
                    row = cursor.fetchone()
                    if row:
                        return {'id': row[0], 'code': row[1], 'label': row[2]}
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
    
    def get_meteo_status_action(self, obj):
        """Retourne les détails du statut d'action si expand=meteo_status_action_id"""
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
    
    def get_priority_needs(self, obj):
        """Retourne les détails des besoins prioritaires si expand=priority_needs_id"""
        expand = self.context.get('request', None)
        if expand and 'priority_needs_id' in expand.query_params.get('expand', ''):
            if obj.priority_needs_id:
                from django.db import connection
                with connection.cursor() as cursor:
                    cursor.execute(
                        'SELECT * FROM meteo.meteo_priority_needs WHERE id = %s',
                        [obj.priority_needs_id]
                    )
                    row = cursor.fetchone()
                    if row and cursor.description:
                        # Créer un dictionnaire avec les noms de colonnes
                        columns = [col[0] for col in cursor.description]
                        return dict(zip(columns, row))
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
        if 'province_id' not in expand_fields:
            data.pop('province', None)
        
        if 'commune_id' not in expand_fields:
            data.pop('commune', None)
        
        if 'zone_id' not in expand_fields:
            data.pop('zone', None)
        
        if 'colline_id' not in expand_fields:
            data.pop('colline', None)
        
        if 'indicator_id' not in expand_fields:
            data.pop('indicator', None)
        
        if 'indicator_type_source_id' not in expand_fields:
            data.pop('indicator_type_source', None)
        
        if 'meteo_status_action_id' not in expand_fields:
            data.pop('meteo_status_action', None)
        
        if 'admin_id' not in expand_fields:
            data.pop('admin', None)
        
        if 'priority_needs_id' not in expand_fields:
            data.pop('priority_needs', None)
        
        return data


class InsertMeteoIndicatorMeasureSerializer(serializers.ModelSerializer):
    """Création / modification"""

    class Meta:
        model = MeteoIndicatorMeasure
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class MeteoIndicatorMeasureSummarySerializer(serializers.ModelSerializer):
    """Résumé (si utilisé dans tes endpoints summary)"""

    class Meta:
        model = MeteoIndicatorMeasure
        fields = [
            'id', 'indicator_id', 'measured_at', 'quality',
            'province_id', 'commune_id', 'latitude', 'longitude',
            'rain1hmm', 'rain3hmm', 'wind', 'waterlevelclass',
            'created_at'
        ]

# ==========================
# AJOUT: Serializer de commande pour traiter un RAW Kobo
# ==========================
class ProcessRawKoboToMeasureSerializer(serializers.Serializer):
    """
    Serializer d'entrée pour déclencher le traitement d'un enregistrement brut
    stocké dans meteo_json_observation.
    """
    id_json = serializers.IntegerField()

    # Optionnels: si tu veux fixer ces valeurs au moment du traitement
    indicator_id = serializers.IntegerField(required=False, allow_null=True)
    indicator_type_source_id = serializers.IntegerField(required=False, allow_null=True)
    meteo_status_action_id = serializers.IntegerField(required=False, allow_null=True)

    # Optionnel: si tu as déjà des IDs admin (sinon on mappe par code plus bas)
    province_id = serializers.IntegerField(required=False, allow_null=True)
    commune_id = serializers.IntegerField(required=False, allow_null=True)
    zone_id = serializers.IntegerField(required=False, allow_null=True)
    colline_id = serializers.IntegerField(required=False, allow_null=True)


        #     'id',
        #     'indicator_id',
        #     'measured_at',
        #     'quality',
        #     'PROVINCE_ID',
        #     'COMMUNE_ID',
        #     'ZONE_ID',
        #     'COLLINE_ID',
        #     'latitude',
        #     'longitude',
        #     'Rain1hMm',
        #     'Rain3hMm',
        #     'Wind',
        #     'WaterLevelClass',
        #     'created_at',
        # ]

