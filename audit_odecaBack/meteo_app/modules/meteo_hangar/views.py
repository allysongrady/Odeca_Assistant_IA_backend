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
        'colline_id',
        'province_id',
        'commune_id',
        'zone_id',
    ]
    permit_list_expands = [
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
        'commune_id__province_id',
        'zone_id__commune_id',
        'colline_id__zone_id'
    ]