from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoEcoles
from .serializers import InsertMeteoEcolesSerializer, MeteoEcolesSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

class MeteoEcolesAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = MeteoEcoles.objects.all().order_by('id_ecole')
    serializer_class_read=MeteoEcolesSerializer
    serializer_class_write = InsertMeteoEcolesSerializer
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
        'secterens',
        'nom_ecole',
        'code_ecole',
    ]