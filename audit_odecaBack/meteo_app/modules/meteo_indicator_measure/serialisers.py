"""
    Author: Generated
    description: Serializers pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
from rest_framework import serializers
from .models import MeteoIndicatorMeasure
from .history_models import MeteoAlertHistory


class MeteoAlertHistorySerializer(serializers.ModelSerializer):
    """Serializer pour l'historique des alertes"""
    
    class Meta:
        model = MeteoAlertHistory
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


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
        
        return data


class InsertMeteoIndicatorMeasureSerializer(serializers.ModelSerializer):
    """Serializer pour la création et modification des mesures"""
    
    class Meta:
        model = MeteoIndicatorMeasure
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
    
    def validate(self, data):
        """Validation personnalisée"""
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

