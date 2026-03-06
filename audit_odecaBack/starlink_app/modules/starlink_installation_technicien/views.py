from .serialisers import *
from .models import starlink_installation_technicien
from rest_flex_fields.views import FlexFieldsModelViewSet
# from .filters import starlink_installation_technicienFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installation_technicienAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_installation_technicien.objects.all().order_by('-id_installation_technicien')
    serializer_class_read = J_starlink_installation_technicienSerializer
    serializer_class_write = I_starlink_installation_technicienSerializer
    # filterset_class = starlink_installation_technicienFilter
    search_fields = [
    'id_installation__nom_client',
    'id_installation__code_client',
    'id_installation__personne_contact',
    'id_installation__telephone',
    'id_installation__adresse_email',
    'id_installation__site',
    'id_installation__adresse_site',
    'id_installation__latitude',
    'id_installation__longitude',
    'id_installation__province_id__PROVINCE_NAME',
    'id_installation__province_id__OBJECTIF',
    'id_installation__province_id__PROVINCE_LONGITUDE',
    'id_installation__commune_id__COMMUNE_NAME',
    'id_installation__commune_id__PROVINCE_ID__PROVINCE_NAME',
    'id_installation__commune_id__PROVINCE_ID__OBJECTIF',
    'id_installation__commune_id__PROVINCE_ID__PROVINCE_LONGITUDE',
    'id_installation__zone_id__ZONE_NAME',
    'id_installation__zone_id__COMMUNE_ID__COMMUNE_NAME',
    'id_installation__zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
    'id_installation__zone_id__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
    'id_installation__zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
    'id_installation__zone_id__LATITUDE',
    'id_installation__zone_id__LONGITUDE',
    'id_installation__colline_id__COLLINE_NAME',
    'id_installation__colline_id__ZONE_ID__ZONE_NAME',
    'id_installation__colline_id__ZONE_ID__COMMUNE_ID__COMMUNE_NAME',
    'id_installation__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
    'id_installation__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
    'id_installation__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
    'id_installation__colline_id__ZONE_ID__LATITUDE',
    'id_installation__colline_id__ZONE_ID__LONGITUDE',
    'id_installation__colline_id__LATITUDE',
    'id_installation__colline_id__LONGITUDE',
    'id_installation__numero_kit',
    'id_installation__probleme',
    'id_installation__solution',
    'id_installation__element_restant',
    'id_installation__nom_representant',
    'id_installation__fonction_representant',
    'id_installation__signature_representant',
    'id_installation__path_photo',
    'id_installation__path_signature',
    'id_installation__path_kit_installe',
    'id_installation__facture_kit',
    'id_installation__reference_demande',
    'id_installation__device',
    'id_installation__autre_secteur_activite',
]
    permit_list_expands = [
        'id_installation',
        'id_installation.province_id',
        'id_installation.commune_id',
        'id_installation.commune_id.PROVINCE_ID',
        'id_installation.zone_id',
        'id_installation.zone_id.COMMUNE_ID',
        'id_installation.zone_id.COMMUNE_ID.PROVINCE_ID',
        'id_installation.colline_id',
        'id_installation.colline_id.ZONE_ID',
        'id_installation.colline_id.ZONE_ID.COMMUNE_ID',
        'id_installation.colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        ]