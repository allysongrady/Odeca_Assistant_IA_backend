from meteo_app.modules.meteo_weather_stationmeteo.serializers import MeteoWeatherStationMeteoSerializer
from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.provinces.serialisers import provincesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.collines.models import syst_collines
from localisation_app.modules.provinces.models import syst_provinces
from localisation_app.modules.communes.models import syst_communes
from localisation_app.modules.zones.models import syst_zones
from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from rest_framework import serializers
from .models import MeteoAlertInterne


"""Serializer pour colline avec les champs exacts demandés"""
class CollineNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = syst_collines
        fields = ['COLLINE_ID', 'COLLINE_NAME', 'ZONE_ID', 'LATITUDE', 'LONGITUDE']


"""Serializer pour province avec les champs exacts demandés"""
class ProvinceNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = syst_provinces
        fields = ['PROVINCE_ID', 'PROVINCE_NAME', 'OBJECTIF', 'PROVINCE_LATITUDE', 'PROVINCE_LONGITUDE']


"""Serializer pour commune avec les champs exacts demandés"""
class CommuneNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = syst_communes
        fields = ['COMMUNE_ID', 'COMMUNE_NAME', 'PROVINCE_ID', 'COMMUNE_LATITUDE', 'COMMUNE_LONGITUDE', 'POLYGON']


"""Serializer pour zone avec les champs exacts demandés"""
class ZoneNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = syst_zones
        fields = ['ZONE_ID', 'ZONE_NAME', 'COMMUNE_ID', 'LATITUDE', 'LONGITUDE']


"""Serializer pour station avec les champs exacts demandés"""
class StationNestedSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoWeatherStationMeteo
        fields = [
            'id', 'station_id', 'description', 'nom', 'persone_nom', 'personne_prenom',
            'personne_email', 'personne_tel', 'latitude', 'longitude', 'timezone',
            'etat_station', 'province_id', 'commune_id', 'zone_id', 'colline_id'
        ]


"""Serializer avec tous les objets nested"""
class MeteoAlertInterneSerializer(serializers.ModelSerializer):
    colline_id = CollineNestedSerializer(read_only=True)
    station_id = StationNestedSerializer(read_only=True)
    province_id = ProvinceNestedSerializer(read_only=True)
    commune_id = CommuneNestedSerializer(read_only=True)
    zone_id = ZoneNestedSerializer(read_only=True)

    class Meta:
        model = MeteoAlertInterne
        fields = [
            'alert_interne_id', 'severity', 'indicateur', 'date_save',
            'statut_alert_interne', 'id_config', 'colline_id', 'station_id',
            'province_id', 'commune_id', 'zone_id'
        ]


"""Sérialiseur pour l'insertion de MeteoAlertInterne"""
class InsertMeteoAlertInterneSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoAlertInterne
        fields = "__all__"