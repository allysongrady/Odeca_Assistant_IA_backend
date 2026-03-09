from .serialisers import J_starlink_installationSerializer,I_starlink_installationSerializer
from cafe_app.utils import CustomPagination
from .models import starlink_installation
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_installationFilter
from django.db import transaction
from rest_framework.response import Response
from rest_framework import status
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installationAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = starlink_installation.objects.all().order_by('-date_insertion')
    serializer_class_read = J_starlink_installationSerializer
    serializer_class_write = I_starlink_installationSerializer
    filterset_class = starlink_installationFilter
    search_fields = [
    'nom_client',
    'code_client',
    'personne_contact',
    'telephone',
    'adresse_email',
    'site',
    'adresse_site',
    'latitude',
    'longitude',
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
    'type_kit_id__nom',
    'type_kit_id__image',
    'type_abonnement_id__description',
    'numero_kit',
    'probleme',
    'solution',
    'element_restant',
    'nom_representant',
    'fonction_representant',
    'signature_representant',
    'path_photo',
    'path_signature',
    'path_kit_installe',
    'facture_kit',
    'reference_demande',
    'device',
    'autre_secteur_activite',
    'id_secteur_activite__secteur_activite'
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
    'type_kit_id',
    'type_abonnement_id',
    'id_secteur_activite',
    
        ]
    pagination_class=CustomPagination
    
