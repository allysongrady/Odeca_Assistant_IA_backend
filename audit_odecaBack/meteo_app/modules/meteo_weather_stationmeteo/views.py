from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoWeatherStationMeteo
from .serializers import InsertMeteoWeatherStationSerializer, MeteoWeatherStationMeteoSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class MeteoWeatherStationMeteoAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = MeteoWeatherStationMeteo.objects.all().order_by('id')
    serializer_class_read=MeteoWeatherStationMeteoSerializer
    serializer_class_write = InsertMeteoWeatherStationSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination 

    filterset_fields = [
      'province_id',
      'commune_id',
      'commune_id__PROVINCE_ID',
      'zone_id',
      'zone_id__COMMUNE_ID',
      'zone_id__COMMUNE_ID__PROVINCE_ID',
      'colline_id',
      'colline_id__ZONE_ID',
      'colline_id__ZONE_ID__COMMUNE_ID',
      'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
    ]

    permit_list_expands = [
        'province_id',
        'commune_id',
        'commune_id.PROVINCE_ID',
        'zone_id',
        'zone_id.COMMUNE_ID',
        'zone_id.COMMUNE_ID.PROVINCE_ID',
        'colline_id',
        'colline_id.ZONE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
    ]

    search_fields = [
        'station_id',
        'description',
        'nom',
        'persone_nom',
        'personne_prenom',
        'personne_email',
        'personne_tel',
        'timezone',
        'altitude',
        'temperature',
        'humidite',
        'precipitation_24h',
        'vitesse_vent',
        'direction_vent',
        'pression',
        'statut',
        'derniere_mesure',
    ]