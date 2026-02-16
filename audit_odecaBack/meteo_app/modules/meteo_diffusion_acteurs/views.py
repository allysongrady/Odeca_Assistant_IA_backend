# views.py
from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoDiffusionActeurs
from .serializers import MeteoDiffusionActeursSerializer, insertMeteoDiffusionActeursSerializers

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter


class MeteoDiffusionActeursAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoDiffusionActeurs.objects.all().order_by("-date_created")

    serializer_class_read = MeteoDiffusionActeursSerializer
    serializer_class_write = insertMeteoDiffusionActeursSerializers

    filter_backends = [DjangoFilterBackend, SearchFilter]
    pagination_class = CustomPagination

    filterset_fields = [
      'type_acteur_id',
      'canal_id',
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
      'type_acteur_id',
      'canal_id',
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
      'type_acteur_id__label',
      'canal_id__canal_nom',
      'nom',
      'prenom',
      'email',
      'telephone',
      'province_id__PROVINCE_NAME',
      'commune_id__COMMUNE_NAME',
      'commune_id__PROVINCE_ID__PROVINCE_NAME',
      'zone_id__ZONE_NAME',
      'zone_id__COMMUNE_ID__COMMUNE_NAME',
      'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
      'colline_id__COLLINE_NAME',
      'colline_id__ZONE_ID__ZONE_NAME'
    ]
    
