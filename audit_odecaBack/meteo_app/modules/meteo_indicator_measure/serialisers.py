"""
Author: Fixed
description: Serializers pour les mesures d'indicateurs météo + historique alertes
Date: 2026-02-15
"""

from rest_framework import serializers

from .models import MeteoIndicatorMeasure
from .history_models import MeteoAlertHistory
from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
from meteo_app.modules.status_action.models import MeteoStatusAction
from meteo_app.modules.alert.models import MeteoAlert
from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.collines.serialisers import collinesSerializers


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
        req = self.context.get('request')
        if not self._expand_has(req, 'province', 'province_id'):
            return None
        if not obj.province:
            return None
        return provincesSerializers(obj.province).data

    def get_commune(self, obj):
        req = self.context.get('request')
        if not self._expand_has(req, 'commune', 'commune_id'):
            return None
        if not obj.commune:
            return None
        return communesSerializers(obj.commune).data

    def get_zone(self, obj):
        req = self.context.get('request')
        if not self._expand_has(req, 'zone', 'zone_id'):
            return None
        if not obj.zone:
            return None
        return zonesSerializers(obj.zone).data

    def get_colline(self, obj):
        req = self.context.get('request')
        if not self._expand_has(req, 'colline', 'colline_id'):
            return None
        if not obj.colline:
            return None
        return collinesSerializers(obj.colline).data

    def get_alert(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'alert', 'alert_id'):
            return None
        pk = getattr(obj, 'alert_id_id', None)
        if not pk:
            return None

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

