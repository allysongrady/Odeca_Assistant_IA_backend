# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoHangar
from .serializers import MeteoHangarSerializer, insertMeteoHangarSerializers
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class MeteoHangarAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = MeteoHangar.objects.all().order_by('hangar_id')
    serializer_class_read=MeteoHangarSerializer
    serializer_class_write = insertMeteoHangarSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class=CustomPagination 
    search_fields = [
        'nom_hangar'
    ]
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