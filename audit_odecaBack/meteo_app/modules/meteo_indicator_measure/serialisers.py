from rest_framework import serializers
from .models import MeteoIndicatorMeasure
from .history_models import MeteoAlertHistory
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.provinces.serialisers import syst_provincesSerializer
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.communes.serialisers import syst_communesSerializer
from localisation_app.modules.zones.models import syst_zones
from localisation_app.modules.zones.serialisers import syst_zonesSerializer
from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.collines.serialisers import syst_collinesSerializer
from meteo_app.modules.alert.models import MeteoAlert
from meteo_app.modules.alert.serializers import MeteoAlertSerializer
from meteo_app.modules.status_action.models import MeteoStatusAction
from meteo_app.modules.status_action.serializers import MeteoStatusActionSerializer
from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
from meteo_app.modules.type_source.serializers import MeteoIndicatorTypeSourceSerializer

class MeteoAlertHistorySerializer(serializers.ModelSerializer):
    """Serializer pour l'historique des alertes avec support expand"""

    province = serializers.SerializerMethodField()
    commune = serializers.SerializerMethodField()
    zone = serializers.SerializerMethodField()
    colline = serializers.SerializerMethodField()
    alert = serializers.SerializerMethodField()
    meteo_status_action = serializers.SerializerMethodField()
    indicator_measure = serializers.SerializerMethodField()
    indicator_type_source = serializers.SerializerMethodField()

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

        province_pk = getattr(obj, 'province_id_id', None)
        if not province_pk:
            return None

        try:
            province = syst_provinces.objects.get(PROVINCE_ID=province_pk)
            return syst_provincesSerializer(province).data
        except syst_provinces.DoesNotExist:
            return None

    def get_commune(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'commune', 'commune_id'):
            return None

        commune_pk = getattr(obj, 'commune_id_id', None)
        if not commune_pk:
            return None

        try:
            commune = syst_communes.objects.get(COMMUNE_ID=commune_pk)
            return syst_communesSerializer(commune).data
        except syst_communes.DoesNotExist:
            return None

    def get_zone(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'zone', 'zone_id'):
            return None

        zone_pk = getattr(obj, 'zone_id_id', None)
        if not zone_pk:
            return None

        try:
            zone = syst_zones.objects.get(ZONE_ID=zone_pk)
            return syst_zonesSerializer(zone).data
        except syst_zones.DoesNotExist:
            return None

    def get_colline(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'colline', 'colline_id'):
            return None

        colline_pk = getattr(obj, 'colline_id_id', None)
        if not colline_pk:
            return None


        try:
            colline = syst_collines.objects.get(COLLINE_ID=colline_pk)
            return syst_collinesSerializer(colline).data
        except syst_collines.DoesNotExist:
            return None

    def get_alert(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'alert', 'alert_id'):
            return None

        alert_pk = getattr(obj, 'alert_id_id', None)
        if not alert_pk:
            return None

        try:
            alert = MeteoAlert.objects.get(id=alert_pk)
            return MeteoAlertSerializer(alert).data
        except MeteoAlert.DoesNotExist:
            return None

    def get_meteo_status_action(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'meteo_status_action', 'meteo_status_action_id'):
            return None

        status_pk = getattr(obj, 'meteo_status_action_id_id', None)
        if not status_pk:
            return None

        try:
            st = MeteoStatusAction.objects.get(id=status_pk)
            return MeteoStatusActionSerializer(st).data
        except MeteoStatusAction.DoesNotExist:
            return None

    def get_indicator_type_source(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'indicator_type_source', 'indicator_type_source_id'):
            return None

        src_pk = getattr(obj, 'indicator_type_source_id_id', None)
        if not src_pk:
            return None


        try:
            src = MeteoIndicatorTypeSource.objects.get(id=src_pk)
            return MeteoIndicatorTypeSourceSerializer(src).data
        except MeteoIndicatorTypeSource.DoesNotExist:
            return None

    def get_indicator_measure(self, obj):
        request = self.context.get('request')
        if not self._expand_has(request, 'indicator_measure', 'indicator_measure_id'):
            return None

        measure_pk = getattr(obj, 'indicator_measure_id_id', None)
        if not measure_pk:
            return None

        try:
            measure = MeteoIndicatorMeasure.objects.get(id=measure_pk)
            return {
                'id': measure.id,
                'measured_at': getattr(measure, 'measured_at', None),
                'Rain1hMm': getattr(measure, 'Rain1hMm', None),
                'Rain3hMm': getattr(measure, 'Rain3hMm', None),
                'HouseholdsAffected': getattr(measure, 'HouseholdsAffected', None),
                'created_at': getattr(measure, 'created_at', None),
            }
        except MeteoIndicatorMeasure.DoesNotExist:
            return None

    def to_representation(self, instance):
        data = super().to_representation(instance)
        request = self.context.get('request')
        expand_param = request.query_params.get('expand', '') if request else ''
        expand_fields = {x.strip() for x in expand_param.split(',') if x.strip()}

        # Retire les expand non demandés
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
        if 'indicator_type_source' not in expand_fields and 'indicator_type_source_id' not in expand_fields:
            data.pop('indicator_type_source', None)
        if 'indicator_measure' not in expand_fields and 'indicator_measure_id' not in expand_fields:
            data.pop('indicator_measure', None)

        return data