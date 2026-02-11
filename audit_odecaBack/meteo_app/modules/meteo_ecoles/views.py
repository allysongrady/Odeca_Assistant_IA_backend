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
        'colline_id',
        'province_id',
        'commune_id',
        'zone_id',
        'code_ecole',
    ]

    permit_list_expands = [
        'colline_id',
        'province_id',
        'commune_id',
        'zone_id',
        'commune_id__province_id',
        'zone_id__commune_id',
        'colline_id__zone_id'
    ]

    search_fields = [
        'secterens',
        'nom_ecole',
        'code_ecole',
    ]