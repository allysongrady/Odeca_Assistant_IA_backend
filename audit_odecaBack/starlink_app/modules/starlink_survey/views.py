from .serialisers import J_starlink_surveySerializer,I_starlink_surveySerializer
from cafe_app.utils import CustomPagination
from .models import starlink_survey
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_surveyFilter
from django.db import transaction
from rest_framework.response import Response
from rest_framework import status
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_surveyAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = starlink_survey.objects.all().order_by('-date_insertion')
    serializer_class_read = J_starlink_surveySerializer
    serializer_class_write = I_starlink_surveySerializer
    filterset_class = starlink_surveyFilter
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
    'emplacement_id',
    'id_json',
    'obtacle_trouve_id',
    'travaux_id',
    'raison_migration_starlink_id',
    'fournisseur_id',
    'technologie_utilise_id',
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
    'emplacement_id',
    'id_json',
    'obtacle_trouve_id',
    'travaux_id',
    'raison_migration_starlink_id',
    'fournisseur_id',
    'technologie_utilise_id',
        ]
    pagination_class=CustomPagination
    
      
   



