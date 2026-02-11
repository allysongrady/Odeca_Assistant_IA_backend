# serializers_meteo_ecoles.py

from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoWeatherStationMeteo


class MeteoWeatherStationMeteoSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoWeatherStationMeteo
        fields = "__all__"
        expandable_fields = {
          'province_id': provincesSerializers,
          'commune_id': communesSerializers,
          'zone_id': zonesSerializers,
          'colline_id': collinesSerializers,
        }


class InsertMeteoWeatherStationSerializer(FlexFieldsModelSerializer):
    
    class Meta:
        model = MeteoWeatherStationMeteo
        fields = "__all__"
