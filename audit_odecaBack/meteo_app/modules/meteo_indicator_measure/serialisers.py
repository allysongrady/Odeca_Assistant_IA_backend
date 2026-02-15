"""
    Author: Generated
    description: Serializers pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
from rest_framework import serializers
from .models import MeteoIndicatorMeasure
from .history_models import MeteoAlertHistory


class MeteoAlertHistorySerializer(serializers.ModelSerializer):
    """Serializer pour l'historique des alertes avec support expand"""
    
    # Champs expand
    province = serializers.SerializerMethodField()
    commune = serializers.SerializerMethodField()
    zone = serializers.SerializerMethodField()
    colline = serializers.SerializerMethodField()
    alert = serializers.SerializerMethodField()
    meteo_status_action = serializers.SerializerMethodField()
    indicator_measure = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoAlertHistory
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def get_province(self, obj):
        """Retourne les détails de la province si expand=province ou expand=province_id"""
        expand = self.context.get('request', None)
        if expand and ('province' in expand.query_params.get('expand', '') or 'province_id' in expand.query_params.get('expand', '')):
            if obj.province_id:
                from .reference_models import SystProvince
                from .reference_serializers import SystProvinceSerializer
                try:
                    province = SystProvince.objects.get(province_id=obj.province_id)
                    return SystProvinceSerializer(province).data
                except SystProvince.DoesNotExist:
                    return None
        return None
    
    def get_commune(self, obj):
        """Retourne les détails de la commune si expand=commune ou expand=commune_id"""
        expand = self.context.get('request', None)
        if expand and ('commune' in expand.query_params.get('expand', '') or 'commune_id' in expand.query_params.get('expand', '')):
            if obj.commune_id:
                from .reference_models import SystCommune
                from .reference_serializers import SystCommuneSerializer
                try:
                    commune = SystCommune.objects.get(commune_id=obj.commune_id)
                    return SystCommuneSerializer(commune).data
                except SystCommune.DoesNotExist:
                    return None
        return None
    
    def get_zone(self, obj):
        """Retourne les détails de la zone si expand=zone ou expand=zone_id"""
        expand = self.context.get('request', None)
        if expand and ('zone' in expand.query_params.get('expand', '') or 'zone_id' in expand.query_params.get('expand', '')):
            if obj.zone_id:
                from .reference_models import SystZone
                from .reference_serializers import SystZoneSerializer
                try:
                    zone = SystZone.objects.get(zone_id=obj.zone_id)
                    return SystZoneSerializer(zone).data
                except SystZone.DoesNotExist:
                    return None
        return None
    
    def get_colline(self, obj):
        """Retourne les détails de la colline si expand=colline ou expand=colline_id"""
        expand = self.context.get('request', None)
        if expand and ('colline' in expand.query_params.get('expand', '') or 'colline_id' in expand.query_params.get('expand', '')):
            if obj.colline_id:
                from .reference_models import SystColline
                from .reference_serializers import SystCollineSerializer
                try:
                    colline = SystColline.objects.get(colline_id=obj.colline_id)
                    return SystCollineSerializer(colline).data
                except SystColline.DoesNotExist:
                    return None
        return None
    
    def get_alert(self, obj):
        """Retourne les détails de l'alerte si expand=alert ou expand=alert_id"""
        expand = self.context.get('request', None)
        if expand and ('alert' in expand.query_params.get('expand', '') or 'alert_id' in expand.query_params.get('expand', '')):
            if obj.alert_id:
                from meteo_app.modules.alert.models import MeteoAlert
                try:
                    alert = MeteoAlert.objects.get(id=obj.alert_id)
                    return {
                        'id': alert.id,
                        'label': getattr(alert, 'label', None),
                        'description': getattr(alert, 'description', None)
                    }
                except MeteoAlert.DoesNotExist:
                    return None
        return None
    
    def get_meteo_status_action(self, obj):
        """Retourne les détails du statut si expand=meteo_status_action ou expand=meteo_status_action_id"""
        expand = self.context.get('request', None)
        if expand and ('meteo_status_action' in expand.query_params.get('expand', '') or 'meteo_status_action_id' in expand.query_params.get('expand', '')):
            if obj.meteo_status_action_id:
                from meteo_app.modules.status_action.models import MeteoStatusAction
                try:
                    status_action = MeteoStatusAction.objects.get(id=obj.meteo_status_action_id)
                    return {
                        'id': status_action.id,
                        'label': status_action.label,
                        'description': getattr(status_action, 'description', None)
                    }
                except MeteoStatusAction.DoesNotExist:
                    return None
        return None
    
    def get_indicator_measure(self, obj):
        """Retourne les détails de la mesure si expand=indicator_measure ou expand=indicator_measure_id"""
        expand = self.context.get('request', None)
        if expand and ('indicator_measure' in expand.query_params.get('expand', '') or 'indicator_measure_id' in expand.query_params.get('expand', '')):
            if obj.indicator_measure_id:
                try:
                    measure = MeteoIndicatorMeasure.objects.get(id=obj.indicator_measure_id)
                    return {
                        'id': measure.id,
                        'measured_at': measure.measured_at,
                        'rain1hmm': measure.rain1hmm,
                        'rain3hmm': measure.rain3hmm,
                        'householdsaffected': measure.householdsaffected,
                        'created_at': measure.created_at
                    }
                except MeteoIndicatorMeasure.DoesNotExist:
                    return None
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
        if 'province' not in expand_fields and 'province_id' not in expand_fields:
            data.pop('province', None)
        
        if 'commune' not in expand_fields and 'commune_id' not in expand_fields:
            data.pop('commune', None)
        
        if 'zone' not in expand_fields and 'zone_id' not in expand_fields:
            data.pop('zone', None)
        
        if 'colline' not in expand_fields and 'colline_id' not in expand_fields:
            data.pop('colline', None)
        
        if 'alert' not in expand_fields and 'alert_id' not in expand_fields:
            data.pop('alert', None)
        
        if 'meteo_status_action' not in expand_fields and 'meteo_status_action_id' not in expand_fields:
            data.pop('meteo_status_action', None)
        
        if 'indicator_measure' not in expand_fields and 'indicator_measure_id' not in expand_fields:
            data.pop('indicator_measure', None)
        
        return data


class MeteoIndicatorMeasureSerializer(serializers.ModelSerializer):
    """Serializer pour la lecture des mesures avec expand"""
    
    # Champs calculés
    alert_level = serializers.SerializerMethodField()
    impact_severity = serializers.SerializerMethodField()
    has_media = serializers.SerializerMethodField()
    has_impact = serializers.SerializerMethodField()
    
    # Champs expand via SerializerMethodField
    province = serializers.SerializerMethodField()
    commune = serializers.SerializerMethodField()
    zone = serializers.SerializerMethodField()
    colline = serializers.SerializerMethodField()
    alert_history = serializers.SerializerMethodField()
    indicator = serializers.SerializerMethodField()
    indicator_type_source = serializers.SerializerMethodField()
    meteo_status_action = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoIndicatorMeasure
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def get_alert_level(self, obj):
        """Calcule le niveau d'alerte"""
        from .utils import get_alert_level
        return get_alert_level(obj)
    
    def get_impact_severity(self, obj):
        """Calcule la sévérité de l'impact"""
        from .utils import calculate_impact_severity
        return calculate_impact_severity(obj)
    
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
        """Retourne les détails de la province si expand=province"""
        expand = self.context.get('request', None)
        if expand and 'province' in expand.query_params.get('expand', ''):
            if obj.province_id:
                from .reference_models import SystProvince
                from .reference_serializers import SystProvinceSerializer
                try:
                    province = SystProvince.objects.get(province_id=obj.province_id)
                    return SystProvinceSerializer(province).data
                except SystProvince.DoesNotExist:
                    return None
        return None
    
    def get_commune(self, obj):
        """Retourne les détails de la commune si expand=commune"""
        expand = self.context.get('request', None)
        if expand and 'commune' in expand.query_params.get('expand', ''):
            if obj.commune_id:
                from .reference_models import SystCommune
                from .reference_serializers import SystCommuneSerializer
                try:
                    commune = SystCommune.objects.get(commune_id=obj.commune_id)
                    return SystCommuneSerializer(commune).data
                except SystCommune.DoesNotExist:
                    return None
        return None
    
    def get_zone(self, obj):
        """Retourne les détails de la zone si expand=zone"""
        expand = self.context.get('request', None)
        if expand and 'zone' in expand.query_params.get('expand', ''):
            if obj.zone_id:
                from .reference_models import SystZone
                from .reference_serializers import SystZoneSerializer
                try:
                    zone = SystZone.objects.get(zone_id=obj.zone_id)
                    return SystZoneSerializer(zone).data
                except SystZone.DoesNotExist:
                    return None
        return None
    
    def get_colline(self, obj):
        """Retourne les détails de la colline si expand=colline"""
        expand = self.context.get('request', None)
        if expand and 'colline' in expand.query_params.get('expand', ''):
            if obj.colline_id:
                from .reference_models import SystColline
                from .reference_serializers import SystCollineSerializer
                try:
                    colline = SystColline.objects.get(colline_id=obj.colline_id)
                    return SystCollineSerializer(colline).data
                except SystColline.DoesNotExist:
                    return None
        return None
    
    def get_alert_history(self, obj):
        """Retourne l'historique des alertes si expand=alert_history"""
        expand = self.context.get('request', None)
        if expand and 'alert_history' in expand.query_params.get('expand', ''):
            from .history_models import MeteoAlertHistory
            history = MeteoAlertHistory.objects.filter(indicator_measure_id=obj.id)
            return MeteoAlertHistorySerializer(history, many=True).data
        return None
    
    def get_indicator(self, obj):
        """Retourne les détails de l'indicateur si expand=indicator ou expand=indicator_id"""
        expand = self.context.get('request', None)
        if expand and ('indicator' in expand.query_params.get('expand', '') or 'indicator_id' in expand.query_params.get('expand', '')):
            if obj.indicator_id:
                from meteo_app.modules.indicateur.models import MeteoIndicator
                try:
                    indicator = MeteoIndicator.objects.get(id=obj.indicator_id)
                    return {
                        'id': indicator.id,
                        'code': indicator.code,
                        'label': getattr(indicator, 'label', None),
                        'description': getattr(indicator, 'description', None)
                    }
                except MeteoIndicator.DoesNotExist:
                    return None
        return None
    
    def get_indicator_type_source(self, obj):
        """Retourne les détails du type de source si expand=indicator_type_source ou expand=indicator_type_source_id"""
        expand = self.context.get('request', None)
        if expand and ('indicator_type_source' in expand.query_params.get('expand', '') or 'indicator_type_source_id' in expand.query_params.get('expand', '')):
            if obj.indicator_type_source_id:
                from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
                try:
                    type_source = MeteoIndicatorTypeSource.objects.get(id=obj.indicator_type_source_id)
                    return {
                        'id': type_source.id,
                        'label': type_source.label,
                        'description': getattr(type_source, 'description', None)
                    }
                except MeteoIndicatorTypeSource.DoesNotExist:
                    return None
        return None
    
    def get_meteo_status_action(self, obj):
        """Retourne les détails du statut d'action si expand=meteo_status_action ou expand=meteo_status_action_id"""
        expand = self.context.get('request', None)
        if expand and ('meteo_status_action' in expand.query_params.get('expand', '') or 'meteo_status_action_id' in expand.query_params.get('expand', '')):
            if obj.meteo_status_action_id:
                from meteo_app.modules.status_action.models import MeteoStatusAction
                try:
                    status_action = MeteoStatusAction.objects.get(id=obj.meteo_status_action_id)
                    return {
                        'id': status_action.id,
                        'label': status_action.label,
                        'description': getattr(status_action, 'description', None)
                    }
                except MeteoStatusAction.DoesNotExist:
                    return None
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
        if 'province' not in expand_fields:
            data.pop('province', None)
        
        if 'commune' not in expand_fields:
            data.pop('commune', None)
        
        if 'zone' not in expand_fields:
            data.pop('zone', None)
        
        if 'colline' not in expand_fields:
            data.pop('colline', None)
        
        if 'alert_history' not in expand_fields:
            data.pop('alert_history', None)
        
        if 'indicator' not in expand_fields and 'indicator_id' not in expand_fields:
            data.pop('indicator', None)
        
        if 'indicator_type_source' not in expand_fields and 'indicator_type_source_id' not in expand_fields:
            data.pop('indicator_type_source', None)
        
        if 'meteo_status_action' not in expand_fields and 'meteo_status_action_id' not in expand_fields:
            data.pop('meteo_status_action', None)
        
        return data


class InsertMeteoIndicatorMeasureSerializer(serializers.ModelSerializer):
    """Serializer pour la création et modification des mesures"""
    
    class Meta:
        model = MeteoIndicatorMeasure
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def validate(self, data):
        """Validation personnalisée"""
        # Validation du meteo_status_action_id
        if data.get('meteo_status_action_id') is not None:
            # Vérifier que l'ID existe dans la table meteo_status_action
            from django.db import connection
            with connection.cursor() as cursor:
                cursor.execute(
                    'SELECT COUNT(*) FROM meteo.meteo_status_action WHERE id = %s',
                    [data['meteo_status_action_id']]
                )
                count = cursor.fetchone()[0]
                if count == 0:
                    raise serializers.ValidationError({
                        'meteo_status_action_id': f"Le statut d'action {data['meteo_status_action_id']} n'existe pas. Veuillez utiliser un ID valide ou omettre ce champ pour utiliser la valeur par défaut."
                    })
        
        # Validation des coordonnées GPS
        if data.get('latitude') is not None:
            if not -90 <= data['latitude'] <= 90:
                raise serializers.ValidationError({
                    'latitude': 'La latitude doit être entre -90 et 90'
                })
        
        if data.get('longitude') is not None:
            if not -180 <= data['longitude'] <= 180:
                raise serializers.ValidationError({
                    'longitude': 'La longitude doit être entre -180 et 180'
                })
        
        # Validation des valeurs de pluie (ne peuvent pas être négatives)
        rain_fields = ['rain1hmm', 'rain1hvaluemm', 'rain3hmm', 'rain3hvaluemm']
        for field in rain_fields:
            if data.get(field) is not None and data[field] < 0:
                raise serializers.ValidationError({
                    field: f'{field} ne peut pas être négatif'
                })
        
        # Validation des impacts (ne peuvent pas être négatifs)
        impact_fields = ['householdsaffected', 'peopledisplaced', 'injured', 'deaths', 'watermarkcm']
        for field in impact_fields:
            if data.get(field) is not None and data[field] < 0:
                raise serializers.ValidationError({
                    field: f'{field} ne peut pas être négatif'
                })
        
        return data


class MeteoIndicatorMeasureSummarySerializer(serializers.ModelSerializer):
    """Serializer pour un résumé des mesures"""
    
    class Meta:
        model = MeteoIndicatorMeasure
        fields = [
            'id', 'indicator_id', 'measured_at', 'quality',
            'province_id', 'commune_id', 'latitude', 'longitude',
            'rain1hmm', 'rain3hmm', 'wind', 'waterlevelclass',
            'created_at'
        ]
