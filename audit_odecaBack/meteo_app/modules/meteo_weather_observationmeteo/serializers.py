# serializers_meteo_observation.py

from rest_framework import serializers
from .models import MeteoWeatherStationObservation
from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo


def _expand_fk(value):
    """Si value est un objet relation chargé (select_related), renvoyer un dict id + name."""
    if value is None:
        return None
    if not hasattr(value, '__class__') or not hasattr(value, 'pk'):
        return value
    name = (
        getattr(value, 'PROVINCE_NAME', None)
        or getattr(value, 'COMMUNE_NAME', None)
        or getattr(value, 'ZONE_NAME', None)
        or getattr(value, 'COLLINE_NAME', None)
        or getattr(value, 'label', None)
        or getattr(value, 'nom', None)
    )
    return {'id': value.pk, 'name': name}


class MeteoWeatherStationMeteoNestedSerializer(serializers.ModelSerializer):
    """Détails de la station ; province_id, commune_id, zone_id, colline_id en objet si expand."""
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
            'indicator_type_source_id',
        ]

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        for key in ('province_id', 'commune_id', 'zone_id', 'colline_id', 'indicator_type_source_id'):
            val = getattr(instance, key, None)
            if val is not None and hasattr(val, 'pk'):
                ret[key] = _expand_fk(val)
        return ret


class J_MeteoWeatherStationObservationSerializer(serializers.ModelSerializer):
    """Lecture avec station en objet (expand=station, station.colline_id, etc.)."""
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
        """Station en objet (utilise la relation station si select_related, sinon lookup par station_id)."""
        ret = super().to_representation(instance)
        station = getattr(instance, 'station', None)
        if station is not None:
            ret['station_id'] = MeteoWeatherStationMeteoNestedSerializer(station).data
        else:
            code = getattr(instance, 'station_id', None)
            if code:
                try:
                    station = MeteoWeatherStationMeteo.objects.get(station_id=code)
                    ret['station_id'] = MeteoWeatherStationMeteoNestedSerializer(station).data
                except MeteoWeatherStationMeteo.DoesNotExist:
                    pass
            if 'station_id' not in ret or ret['station_id'] is None:
                ret['station_id'] = {
                    'id': None, 'station_id': code, 'description': None, 'nom': None,
                    'persone_nom': None, 'personne_prenom': None, 'personne_email': None,
                    'personne_tel': None, 'latitude': None, 'longitude': None, 'timezone': None,
                    'etat_station': None, 'province_id': None, 'commune_id': None,
                    'zone_id': None, 'colline_id': None, 'indicator_type_source_id': None,
                }
        return ret


# class I_MeteoWeatherStationObservationSerializer(serializers.ModelSerializer):
#     """Serializer pour l'insertion (création)"""
#     class Meta:
#         model = MeteoWeatherStationObservation
#         fields = "__all__"

# class I_MeteoWeatherStationObservationSerializer(serializers.ModelSerializer):

#     class Meta:
#         model = MeteoWeatherStationObservation
#         fields = "__all__"
#         read_only_fields = ("id", "code", "created_at", "updated_at")

#     """Écriture : accepter station_id (code) au lieu de station."""
#     station_id = serializers.CharField(required=False, allow_null=True, write_only=True)

#     class Meta:
#         model = MeteoWeatherStationObservation
#         fields = [
#             'id', 'obs_time_utc', 'obs_time_local', 'epoch',
#             'solar_radiation_high', 'uv_high', 'winddir_avg',
#             'humidity_high', 'humidity_low', 'humidity_avg',
#             'temp_high', 'temp_low', 'temp_avg',
#             'windspeed_high', 'windspeed_low', 'windspeed_avg',
#             'windgust_high', 'windgust_low', 'windgust_avg',
#             'dewpt_high', 'dewpt_low', 'dewpt_avg',
#             'windchill_high', 'windchill_low', 'windchill_avg',
#             'heatindex_high', 'heatindex_low', 'heatindex_avg',
#             'pressure_max', 'pressure_min', 'pressure_trend',
#             'precip_rate', 'precip_total', 'qc_status',
#             'created_at', 'updated_at', 'station_id', 'alert_processed',
#         ]

#     def create(self, validated_data):
#         sid = validated_data.pop('station_id', None)
#         instance = super().create(validated_data)
#         if sid is not None:
#             instance.station_id = sid
#             instance.save(update_fields=['station_id'])
#         return instance

#     def update(self, instance, validated_data):
#         sid = validated_data.pop('station_id', None)
#         instance = super().update(instance, validated_data)
#         if sid is not None:
#             instance.station_id = sid
#             instance.save(update_fields=['station_id'])
#         return instance

class I_MeteoWeatherStationObservationSerializer(serializers.ModelSerializer):
    """
    Écriture : accepter station_id (code) comme simple string.
    code est généré automatiquement côté modèle (save()).
    """

    station_id = serializers.CharField(required=False, allow_null=True)

    class Meta:
        model = MeteoWeatherStationObservation
        fields = [
            'id',
            'code',  # ✅ AJOUTÉ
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
        read_only_fields = ("id", "code", "created_at", "updated_at")

    def create(self, validated_data):
        # ✅ une seule requête DB
        return MeteoWeatherStationObservation.objects.create(**validated_data)

    def update(self, instance, validated_data):
        # ✅ update standard
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance
