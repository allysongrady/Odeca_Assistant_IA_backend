"""
Author: Fixed
description: Serializers pour les mesures d'indicateurs météo + historique alertes
Date: 2026-02-15
"""

from rest_framework import serializers

from .models import MeteoIndicatorMeasure
from .history_models import MeteoAlertHistory


# ==========================================================
# 1) ALERT HISTORY (FIX FK: utiliser *_id_id)
# ==========================================================
class MeteoAlertHistorySerializer(serializers.ModelSerializer):
    province = serializers.SerializerMethodField()
    commune = serializers.SerializerMethodField()
    zone = serializers.SerializerMethodField()
    colline = serializers.SerializerMethodField()
    alert = serializers.SerializerMethodField()
    meteo_status_action = serializers.SerializerMethodField()
    indicator_type_source = serializers.SerializerMethodField()
    indicator_measure = serializers.SerializerMethodField()

    class Meta:
        model = MeteoAlertHistory
        fields = '__all__'
        read_only_fields = ['id', 'created_at']

    def _expand_has(self, request, *names: str) -> bool:
        if not request:
            return False
        expand_param = request.query_params.get('expand', '') or ''
        expand_fields = {x.strip() for x in expand_param.split(',') if x.strip()}
        return any(n in expand_fields for n in names)

    def get_province(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'province', 'province_id'):
            return None
        pk = getattr(obj, 'province_id_id', None)
        if not pk:
            return None
        from localisation_app.modules.provinces.models import syst_provinces
        try:
            province = syst_provinces.objects.get(PROVINCE_ID=pk)
            return {'PROVINCE_ID': province.PROVINCE_ID, 'PROVINCE_NAME': province.PROVINCE_NAME}
        except syst_provinces.DoesNotExist:
            return None

    def get_commune(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'commune', 'commune_id'):
            return None
        pk = getattr(obj, 'commune_id_id', None)
        if not pk:
            return None
        from localisation_app.modules.communes.models import syst_communes
        try:
            commune = syst_communes.objects.get(COMMUNE_ID=pk)
            return {'COMMUNE_ID': commune.COMMUNE_ID, 'COMMUNE_NAME': commune.COMMUNE_NAME}
        except syst_communes.DoesNotExist:
            return None

    def get_zone(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'zone', 'zone_id'):
            return None
        pk = getattr(obj, 'zone_id_id', None)
        if not pk:
            return None
        from localisation_app.modules.zones.models import syst_zones
        try:
            zone = syst_zones.objects.get(ZONE_ID=pk)
            return {'ZONE_ID': zone.ZONE_ID, 'ZONE_NAME': zone.ZONE_NAME}
        except syst_zones.DoesNotExist:
            return None

    def get_colline(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'colline', 'colline_id'):
            return None
        pk = getattr(obj, 'colline_id_id', None)
        if not pk:
            return None
        from localisation_app.modules.collines.models import syst_collines
        try:
            colline = syst_collines.objects.get(COLLINE_ID=pk)
            return {'COLLINE_ID': colline.COLLINE_ID, 'COLLINE_NAME': colline.COLLINE_NAME}
        except syst_collines.DoesNotExist:
            return None

    def get_alert(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'alert', 'alert_id'):
            return None
        pk = getattr(obj, 'alert_id_id', None)
        if not pk:
            return None
        from meteo_app.modules.alert.models import MeteoAlert
        try:
            alert = MeteoAlert.objects.get(id=pk)
            return {'id': alert.id, 'code': alert.code, 'label': alert.label, 'description': alert.description}
        except MeteoAlert.DoesNotExist:
            return None

    def get_meteo_status_action(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'meteo_status_action', 'meteo_status_action_id'):
            return None
        pk = getattr(obj, 'meteo_status_action_id_id', None)
        if not pk:
            return None
        from meteo_app.modules.status_action.models import MeteoStatusAction
        try:
            st = MeteoStatusAction.objects.get(id=pk)
            return {'id': st.id, 'label': st.label}
        except MeteoStatusAction.DoesNotExist:
            return None

    def get_indicator_type_source(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'indicator_type_source', 'indicator_type_source_id'):
            return None
        pk = getattr(obj, 'indicator_type_source_id_id', None)
        if not pk:
            return None
        from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
        try:
            src = MeteoIndicatorTypeSource.objects.get(id=pk)
            return {'id': src.id, 'label': src.label}
        except MeteoIndicatorTypeSource.DoesNotExist:
            return None

    def get_indicator_measure(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'indicator_measure', 'indicator_measure_id'):
            return None
        pk = getattr(obj, 'indicator_measure_id_id', None)
        if not pk:
            return None
        try:
            measure = MeteoIndicatorMeasure.objects.get(id=pk)
            return {
                'id': measure.id,
                'measured_at': getattr(measure, 'measured_at', None),
                'Rain1hMm': getattr(measure, 'Rain1hMm', None),
                'Rain3hMm': getattr(measure, 'Rain3hMm', None),
                'HouseholdsAffected': getattr(measure, 'HouseholdsAffected', None),
            }
        except MeteoIndicatorMeasure.DoesNotExist:
            return None


# ==========================================================
# 2) INDICATOR MEASURE (les 3 serializers attendus par views.py)
# ==========================================================
class MeteoIndicatorMeasureSerializer(serializers.ModelSerializer):
    """Lecture"""

    class Meta:
        model = MeteoIndicatorMeasure
        fields = '__all__'
        read_only_fields = ['id', 'created_at']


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
            'id',
            'indicator_id',
            'measured_at',
            'quality',
            'PROVINCE_ID',
            'COMMUNE_ID',
            'ZONE_ID',
            'COLLINE_ID',
            'latitude',
            'longitude',
            'Rain1hMm',
            'Rain3hMm',
            'Wind',
            'WaterLevelClass',
            'created_at',
        ]