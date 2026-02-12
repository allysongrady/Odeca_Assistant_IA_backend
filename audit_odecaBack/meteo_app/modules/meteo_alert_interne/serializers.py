# serializers_meteo_alert_interne.py

from meteo_app.modules.meteo_weather_stationmeteo.serializers import MeteoWeatherStationMeteoSerializer
from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoAlertInterne


class MeteoAlertInterneSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoAlertInterne
        fields = "__all__"
        expandable_fields = {
            'province_id': provincesSerializers,
            'commune_id': communesSerializers,
            'zone_id': zonesSerializers,
            'colline_id': collinesSerializers,
            'station_id': MeteoWeatherStationMeteoSerializer,
        }


class InsertMeteoAlertInterneSerializer(FlexFieldsModelSerializer):
    """Sérialiseur pour l'insertion de MeteoAlertInterne"""
    
    class Meta:
        model = MeteoAlertInterne
        fields = "__all__"