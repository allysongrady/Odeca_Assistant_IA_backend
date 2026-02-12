# views.py

from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoIncident
from .serializers import MeteoIncidentSerializer, InsertMeteoIncidentSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class MeteoIncidentAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoIncident.objects.all().order_by('-date_save')
    serializer_class_read = MeteoIncidentSerializer
    serializer_class_write = InsertMeteoIncidentSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination
    
    filterset_fields = [
      'user_id',
      'user_id__profil_id',
      'user_id__fonction_id',
      'id_alert',
    ]

    permit_list_expands = [
        'user_id',
        'user_id.profil_id',
        'user_id.fonction_id',
        'id_alert',
        'id_alert.colline_id',
        'id_alert.colline_id.ZONE_ID',
        'id_alert.colline_id.ZONE_ID.COMMUNE_ID',
        'id_alert.colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        'id_alert.station_id',
        'id_alert.station_id.province_id',
        'id_alert.station_id.commune_id',
        'id_alert.station_id.commune_id.PROVINCE_ID',
        'id_alert.station_id.zone_id',
        'id_alert.station_id.zone_id.COMMUNE_ID',
        'id_alert.station_id.zone_id.COMMUNE_ID.PROVINCE_ID',
        'id_alert.station_id.colline_id',
        'id_alert.station_id.colline_id.ZONE_ID',
        'id_alert.station_id.colline_id.ZONE_ID.COMMUNE_ID',
        'id_alert.station_id.colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        'id_alert.province_id',
        'id_alert.commune_id',
        'id_alert.commune_id.PROVINCE_ID',
        'id_alert.zone_id',
        'id_alert.zone_id.COMMUNE_ID',
        'id_alert.zone_id.COMMUNE_ID.PROVINCE_ID',
    ]

    search_fields = [
        'type_incident_id',
        'statut_incident',
        'code_intervention',
    ]
    