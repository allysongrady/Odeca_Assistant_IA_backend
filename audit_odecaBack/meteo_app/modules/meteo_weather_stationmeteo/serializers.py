from meteo_app.modules.type_source.models import MeteoIndicatorTypeSource
from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.zones.models import syst_zones
from rest_framework import serializers
from .models import MeteoWeatherStationMeteo


class ProvinceNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = syst_provinces
        fields = ['PROVINCE_ID', 'PROVINCE_NAME', 'OBJECTIF', 'PROVINCE_LATITUDE', 'PROVINCE_LONGITUDE']


class CommuneNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = syst_communes
        fields = ['COMMUNE_ID', 'COMMUNE_NAME', 'PROVINCE_ID', 'COMMUNE_LATITUDE', 'COMMUNE_LONGITUDE', 'POLYGON']


class ZoneNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = syst_zones
        fields = ['ZONE_ID', 'ZONE_NAME', 'COMMUNE_ID', 'LATITUDE', 'LONGITUDE']


class CollineNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = syst_collines
        fields = ['COLLINE_ID', 'COLLINE_NAME', 'ZONE_ID', 'LATITUDE', 'LONGITUDE']


class MeteoWeatherStationMeteoSerializer(serializers.ModelSerializer):
    province_id = ProvinceNestedSerializer()
    commune_id = CommuneNestedSerializer()
    zone_id = ZoneNestedSerializer()
    colline_id = CollineNestedSerializer()
    indicator_type_source_id = MeteoIndicatorTypeSource

    class Meta:
        model = MeteoWeatherStationMeteo
        fields = "__all__"


class InsertMeteoWeatherStationSerializer(serializers.ModelSerializer):

    class Meta:
        model = MeteoWeatherStationMeteo
        fields = "__all__"