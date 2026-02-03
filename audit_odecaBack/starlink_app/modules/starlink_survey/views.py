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
    permit_list_expands = [
         "visibilite_id",
        "travail_id",
        "province_id",
        "commune_id",
        "zone_id",
        "colline_id",
        "obtacle_id",
        "obtacle_trouve_id",
        "emplacement_id",
        "securite_id",
        "travaux_id",
        "id_json",
        "acces_dispose_id",
        "fournisseur_id",
        "technologie_utilise_id",
        "raison_migration_starlink_id",
        ]
    pagination_class=CustomPagination
    
   