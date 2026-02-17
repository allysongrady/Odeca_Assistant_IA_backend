# serializers_meteo_observation.py

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from rest_framework import serializers
from .models import MeteoWeatherStationObservation
from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo


class MeteoWeatherStationMeteoNestedSerializer(serializers.ModelSerializer):
    """Serializer pour les détails de la station (format exact attendu)"""
    class Meta:
        model = MeteoWeatherStationMeteo
        fields = [
            'id',
            'station_id',
            'description',
            'nom',
            'persone_nom',
            'personne_prenom',
            'personne_email',
            'personne_tel',
            'latitude',
            'longitude',
            'timezone',
            'etat_station',
            'province_id',
            'commune_id',
            'zone_id',
            'colline_id',
        ]


class J_MeteoWeatherStationObservationSerializer(serializers.ModelSerializer):
    """Serializer de lecture avec station nested"""
    class Meta:
        model = MeteoWeatherStationObservation
        fields = [
            'id',
            'obs_time_utc',
            'obs_time_local',
            'epoch',
            'solar_radiation_high',
            'uv_high',
            'winddir_avg',
            'humidity_high',
            'humidity_low',
            'humidity_avg',
            'temp_high',
            'temp_low',
            'temp_avg',
            'windspeed_high',
            'windspeed_low',
            'windspeed_avg',
            'windgust_high',
            'windgust_low',
            'windgust_avg',
            'dewpt_high',
            'dewpt_low',
            'dewpt_avg',
            'windchill_high',
            'windchill_low',
            'windchill_avg',
            'heatindex_high',
            'heatindex_low',
            'heatindex_avg',
            'pressure_max',
            'pressure_min',
            'pressure_trend',
            'precip_rate',
            'precip_total',
            'qc_status',
            'created_at',
            'updated_at',
            'station_id',
            'alert_processed',
        ]

    def to_representation(self, instance):
        """Personnaliser la représentation pour inclure la station comme objet"""
        ret = super().to_representation(instance)
        
        # Récupérer la station par son station_id (code)
        try:
            station = MeteoWeatherStationMeteo.objects.get(station_id=instance.station_id)
            ret['station_id'] = MeteoWeatherStationMeteoNestedSerializer(station).data
        except MeteoWeatherStationMeteo.DoesNotExist:
            # Si la station n'existe pas, garder la valeur originale
            ret['station_id'] = {
                'id': None,
                'station_id': instance.station_id,
                'description': None,
                'nom': None,
                'persone_nom': None,
                'personne_prenom': None,
                'personne_email': None,
                'personne_tel': None,
                'latitude': None,
                'longitude': None,
                'timezone': None,
                'etat_station': None,
                'province_id': None,
                'commune_id': None,
                'zone_id': None,
                'colline_id': None,
            }
        
        return ret


# class I_MeteoWeatherStationObservationSerializer(serializers.ModelSerializer):
#     """Serializer pour l'insertion (création)"""
#     class Meta:
#         model = MeteoWeatherStationObservation
#         fields = "__all__"

class I_MeteoWeatherStationObservationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoWeatherStationObservation
        fields = "__all__"
        read_only_fields = ("id", "code", "created_at", "updated_at")
