# views_meteo_alert_interne.py

from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoAlertInterne
from .serializers import InsertMeteoAlertInterneSerializer, MeteoAlertInterneSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class MeteoAlertInterneAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoAlertInterne.objects.all().order_by('-alert_interne_id')
    serializer_class_read = MeteoAlertInterneSerializer
    serializer_class_write = InsertMeteoAlertInterneSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination

    filterset_fields = [
      'colline_id',
      'colline_id__ZONE_ID',
      'colline_id__ZONE_ID__COMMUNE_ID',
      'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
      'station_id',
      'station_id__province_id',
      'station_id__commune_id',
      'station_id__commune_id__PROVINCE_ID',
      'station_id__zone_id',
      'station_id__zone_id__COMMUNE_ID',
      'station_id__zone_id__COMMUNE_ID__PROVINCE_ID',
      'station_id__colline_id',
      'station_id__colline_id__ZONE_ID',
      'station_id__colline_id__ZONE_ID__COMMUNE_ID',
      'station_id__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
      'province_id',
      'commune_id',
      'commune_id__PROVINCE_ID',
      'zone_id',
      'zone_id__COMMUNE_ID',
      'zone_id__COMMUNE_ID__PROVINCE_ID',
  ]

    permit_list_expands = [
        'colline_id',
        'colline_id.ZONE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        'station_id',
        'station_id.province_id',
        'station_id.commune_id',
        'station_id.commune_id.PROVINCE_ID',
        'station_id.zone_id',
        'station_id.zone_id.COMMUNE_ID',
        'station_id.zone_id.COMMUNE_ID.PROVINCE_ID',
        'station_id.colline_id',
        'station_id.colline_id.ZONE_ID',
        'station_id.colline_id.ZONE_ID.COMMUNE_ID',
        'station_id.colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        'province_id',
        'commune_id',
        'commune_id.PROVINCE_ID',
        'zone_id',
        'zone_id.COMMUNE_ID',
        'zone_id.COMMUNE_ID.PROVINCE_ID',
    ]

    search_fields = [
        'colline_id__COLLINE_NAME',
        'colline_id__ZONE_ID__ZONE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__COMMUNE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'colline_id__ZONE_ID__LATITUDE',
        'colline_id__ZONE_ID__LONGITUDE',
        'colline_id__LATITUDE',
        'colline_id__LONGITUDE',
        'station_id__station_id',
        'station_id__description',
        'station_id__nom',
        'station_id__persone_nom',
        'station_id__personne_prenom',
        'station_id__personne_email',
        'station_id__personne_tel',
        'station_id__timezone',
        'station_id__province_id__PROVINCE_NAME',
        'station_id__province_id__OBJECTIF',
        'station_id__province_id__PROVINCE_LONGITUDE',
        'station_id__commune_id__COMMUNE_NAME',
        'station_id__commune_id__PROVINCE_ID__PROVINCE_NAME',
        'station_id__commune_id__PROVINCE_ID__OBJECTIF',
        'station_id__commune_id__PROVINCE_ID__PROVINCE_LONGITUDE',
        'station_id__zone_id__ZONE_NAME',
        'station_id__zone_id__COMMUNE_ID__COMMUNE_NAME',
        'station_id__zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'station_id__zone_id__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'station_id__zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'station_id__zone_id__LATITUDE',
        'station_id__zone_id__LONGITUDE',
        'station_id__colline_id__COLLINE_NAME',
        'station_id__colline_id__ZONE_ID__ZONE_NAME',
        'station_id__colline_id__ZONE_ID__COMMUNE_ID__COMMUNE_NAME',
        'station_id__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'station_id__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'station_id__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'station_id__colline_id__ZONE_ID__LATITUDE',
        'station_id__colline_id__ZONE_ID__LONGITUDE',
        'station_id__colline_id__LATITUDE',
        'station_id__colline_id__LONGITUDE',
        'province_id__PROVINCE_NAME',
        'province_id__OBJECTIF',
        'province_id__PROVINCE_LONGITUDE',
        'commune_id__COMMUNE_NAME',
        'commune_id__PROVINCE_ID__PROVINCE_NAME',
        'commune_id__PROVINCE_ID__OBJECTIF',
        'commune_id__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone_id__ZONE_NAME',
        'zone_id__COMMUNE_ID__COMMUNE_NAME',
        'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'zone_id__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone_id__LATITUDE',
        'zone_id__LONGITUDE',
    ]