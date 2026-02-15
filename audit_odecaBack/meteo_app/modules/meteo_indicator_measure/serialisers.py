"""
    Author: Generated
    description: Serializers pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import MeteoIndicatorMeasure
from .history_models import MeteoAlertHistory


class MeteoAlertHistorySerializer(serializers.ModelSerializer):
    """Serializer pour l'historique des alertes"""
    
    class Meta:
        model = MeteoAlertHistory
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


class MeteoIndicatorMeasureSerializer(FlexFieldsModelSerializer):
    """Serializer pour la lecture des mesures avec expand"""
    
    # Champs calculés
    alert_level = serializers.SerializerMethodField()
    impact_severity = serializers.SerializerMethodField()
    has_media = serializers.SerializerMethodField()
    has_impact = serializers.SerializerMethodField()
    
    class Meta:
        model = MeteoIndicatorMeasure
        fields = '__all__'
        read_only_fields = ['id', 'created_at']
        expandable_fields = {
            'alert_history': (
                'meteo_app.modules.meteo_indicator_measure.serialisers.MeteoAlertHistorySerializer',
                {
                    'source': 'meteoalerthistory_set',
                    'many': True
                }
            ),
        }
    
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
