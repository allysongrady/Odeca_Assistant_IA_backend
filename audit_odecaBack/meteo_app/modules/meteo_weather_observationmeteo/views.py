import os
import requests
from django.utils import timezone
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_flex_fields.views import FlexFieldsModelViewSet

from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoWeatherStationObservation
from .serializers import I_MeteoWeatherStationObservationSerializer, J_MeteoWeatherStationObservationSerializer
from .filters import MeteoWeatherObservationFilter


class MeteoWeatherStationObservationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    """
    CRUD complet sur meteo.meteo_weather_observationmeteo.
    Liste: GET /meteo_weather_observation/
    Détail: GET /meteo_weather_observation/<id>/
    Créer: POST /meteo_weather_observation/
    Modifier: PUT/PATCH /meteo_weather_observation/<id>/
    Supprimer: DELETE /meteo_weather_observation/<id>/
    Filtres: voir MeteoWeatherObservationFilter (dates, station_id, qc_status, alert_processed, plages numériques).
    """

    queryset = MeteoWeatherStationObservation.objects.all().order_by('-obs_time_utc')
    serializer_class = J_MeteoWeatherStationObservationSerializer
    serializer_class_read = J_MeteoWeatherStationObservationSerializer
    serializer_class_write = I_MeteoWeatherStationObservationSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = MeteoWeatherObservationFilter
    pagination_class = CustomPagination

    # Expand autorisés : station + relations de la station (province, commune, zone, colline, type source)
    permit_list_expands = [
        'station',
        'station__province_id',
        'station__commune_id',
        'station__zone_id',
        'station__colline_id',
        'station__indicator_type_source_id',
    ]

    search_fields = [
        'station_id',
    ]

    def get_queryset(self):
        # Ne passer à select_related que les expands autorisés ; accepter colline_id -> station__colline_id, etc.
        allowed = getattr(self, 'permit_list_expands', ())
        expand_param = self.request.query_params.get('expand', '')
        if expand_param and allowed:
            raw = [e.strip() for e in expand_param.split(',') if e.strip()]
            orm_paths = []
            station_relations = {'province_id', 'commune_id', 'zone_id', 'colline_id', 'indicator_type_source_id'}
            for e in raw:
                orm = e.replace('.', '__')
                if orm in allowed:
                    orm_paths.append(orm)
                elif orm in station_relations and f'station__{orm}' in allowed:
                    orm_paths.append(f'station__{orm}')
            filtered = list(dict.fromkeys(orm_paths))
            if filtered:
                try:
                    qp = self.request.query_params
                    if getattr(qp, '_mutable', None) is not None:
                        qp._mutable = True
                    qp['expand'] = ','.join(filtered)
                except (TypeError, AttributeError):
                    pass
        return super().get_queryset()

    ordering_fields = [
        'id',
        'obs_time_utc',
        'obs_time_local',
        'epoch',
        'created_at',
        'updated_at',
        'temp_high',
        'temp_low',
        'temp_avg',
        'humidity_avg',
        'windspeed_high',
        'pressure_max',
        'pressure_min',
        'precip_total',
        'qc_status',
        'alert_processed',
    ]
    ordering = ['-obs_time_utc']
    
    # =====================================================
    #  SYNC WEATHER API - Récupérer 3 dernières observations
    # =====================================================

    @action(detail=False, methods=['get'], url_path='sync-weather')
    def sync_weather(self, request):

        station_code = request.data.get("station_code", "IBUJUM4")

        api_key = "25b75fde1f594040b75fde1f594040bc"
        # os.getenv("WEATHER_API_KEY")

        if not api_key:
            return Response(
                {"error": "API KEY non configurée"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        api_url = "https://api.weather.com/v2/pws/observations/all/1day"

        params = {
            "apiKey": api_key,
            "stationId": station_code,
            "format": "json",
            "units": "e"
        }

        try:
            response = requests.get(api_url, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()

            observations = data.get("observations", [])

            if not observations:
                return Response(
                    {"error": "Aucune observation trouvée"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            last_3 = observations[-3:]
            saved_data = []

            for obs in last_3:

                obs_time_str = obs.get("obsTimeLocal")

                if obs_time_str:
                    observation_time = timezone.datetime.strptime(
                        obs_time_str, "%Y-%m-%d %H:%M:%S"
                    )
                    observation_time = timezone.make_aware(
                        observation_time,
                        timezone.get_current_timezone()
                    )
                else:
                    observation_time = timezone.now()

                # 🔥 Eviter doublons
                exists = MeteoWeatherStationObservation.objects.filter(
                    station_id=station_code,
                    obs_time_local=observation_time
                ).exists()

                if exists:
                    continue

                payload = {
                    "station_id": station_code,
                    "obs_time_utc": obs.get("obsTimeUtc"),
                    "obs_time_local": obs.get("obsTimeLocal"),
                    "epoch": obs.get("epoch"),
                    "solar_radiation_high": obs.get("solarRadiationHigh"),
                    "uv_high": obs.get("uvHigh"),
                    "winddir_avg": obs.get("winddirAvg"),
                    "humidity_high": obs.get("humidityHigh"),
                    "humidity_low": obs.get("humidityLow"),
                    "humidity_avg": obs.get("humidityAvg"),
                    "temp_high": obs.get("imperial", {}).get("tempHigh"),
                    "temp_low": obs.get("imperial", {}).get("tempLow"),
                    "temp_avg": obs.get("imperial", {}).get("tempAvg"),
                    "windspeed_high": obs.get("imperial", {}).get("windspeedHigh"),
                    "windspeed_low": obs.get("imperial", {}).get("windspeedLow"),
                    "windgust_high": obs.get("imperial", {}).get("windgustHigh"),
                    "windgust_low": obs.get("imperial", {}).get("windgustLow"),
                    "windgust_avg": obs.get("imperial", {}).get("windgustAvg"),
                    "dewpt_high": obs.get("imperial", {}).get("dewptHigh"),
                    "dewpt_low": obs.get("imperial", {}).get("dewptLow"),
                    "dewpt_avg": obs.get("imperial", {}).get("dewptAvg"),
                    "windchill_high": obs.get("imperial", {}).get("windchillHigh"),
                    "windchill_low": obs.get("imperial", {}).get("windchillLow"),
                    "windchill_avg": obs.get("imperial", {}).get("windchillAvg"),
                    "heatindex_high": obs.get("imperial", {}).get("heatindexHigh"),
                    "heatindex_low": obs.get("imperial", {}).get("heatindexLow"),
                    "heatindex_avg": obs.get("imperial", {}).get("heatindexAvg"),
                    "pressure_max": obs.get("imperial", {}).get("pressureMax"),
                    "pressure_min": obs.get("imperial", {}).get("pressureMin"),
                    "pressure_trend": obs.get("imperial", {}).get("pressureTrend"),
                    "precip_rate": obs.get("imperial", {}).get("precipRate"),
                    "precip_total": obs.get("imperial", {}).get("precipTotal"),
                    "qc_status": obs.get("qcStatus"),

                    # "temperature": obs.get("imperial", {}).get("temp"),
                    # "humidity": obs.get("humidity"),
                    # "wind_speed": obs.get("imperial", {}).get("windSpeed"),
                    # "observation_time": observation_time,
                }

                serializer = I_MeteoWeatherStationObservationSerializer(data=payload)

                if serializer.is_valid():
                    serializer.save()
                    saved_data.append(serializer.data)
                else:
                    return Response(serializer.errors, status=400)

            return Response(
                {
                    "message": "Synchronisation terminée",
                    "inserted_count": len(saved_data),
                    "data": saved_data
                },
                status=status.HTTP_200_OK
            )

        except requests.RequestException as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )