from .serialisers import *
from .models import starlink_installation_validation_kit
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_installation_validation_kitFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installation_validation_kitAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_installation_validation_kit.objects.all().order_by('-id_validation_starlink_kit')
    serializer_class_read = J_starlink_installation_validation_kitSerializer
    serializer_class_write = I_starlink_installation_validation_kitSerializer
    filterset_class = starlink_installation_validation_kitFilter
    search_fields = [
    'installation_starlink_id__nom_client',
    'installation_starlink_id__code_client',
    'installation_starlink_id__personne_contact',
    'installation_starlink_id__telephone',
    'installation_starlink_id__adresse_email',
    'installation_starlink_id__site',
    'installation_starlink_id__adresse_site',
    'installation_starlink_id__latitude',
    'installation_starlink_id__longitude',
    'installation_starlink_id__province_id__PROVINCE_NAME',
    'installation_starlink_id__province_id__OBJECTIF',
    'installation_starlink_id__province_id__PROVINCE_LONGITUDE',
    'installation_starlink_id__commune_id__COMMUNE_NAME',
    'installation_starlink_id__commune_id__PROVINCE_ID__PROVINCE_NAME',
    'installation_starlink_id__commune_id__PROVINCE_ID__OBJECTIF',
    'installation_starlink_id__commune_id__PROVINCE_ID__PROVINCE_LONGITUDE',
    'installation_starlink_id__zone_id__ZONE_NAME',
    'installation_starlink_id__zone_id__COMMUNE_ID__COMMUNE_NAME',
    'installation_starlink_id__zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
    'installation_starlink_id__zone_id__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
    'installation_starlink_id__zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
    'installation_starlink_id__zone_id__LATITUDE',
    'installation_starlink_id__zone_id__LONGITUDE',
    'installation_starlink_id__colline_id__COLLINE_NAME',
    'installation_starlink_id__colline_id__ZONE_ID__ZONE_NAME',
    'installation_starlink_id__colline_id__ZONE_ID__COMMUNE_ID__COMMUNE_NAME',
    'installation_starlink_id__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
    'installation_starlink_id__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
    'installation_starlink_id__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
    'installation_starlink_id__colline_id__ZONE_ID__LATITUDE',
    'installation_starlink_id__colline_id__ZONE_ID__LONGITUDE',
    'installation_starlink_id__colline_id__LATITUDE',
    'installation_starlink_id__colline_id__LONGITUDE',
    'installation_starlink_id__numero_kit',
    'installation_starlink_id__probleme',
    'installation_starlink_id__solution',
    'installation_starlink_id__element_restant',
    'installation_starlink_id__nom_representant',
    'installation_starlink_id__fonction_representant',
    'installation_starlink_id__signature_representant',
    'installation_starlink_id__path_photo',
    'installation_starlink_id__path_signature',
    'installation_starlink_id__path_kit_installe',
    'installation_starlink_id__facture_kit',
    'installation_starlink_id__reference_demande',
    'installation_starlink_id__device',
    'installation_starlink_id__autre_secteur_activite',
]
    permit_list_expands = [
        'installation_starlink_id',
    'installation_starlink_id.province_id',
    'installation_starlink_id.commune_id',
    'installation_starlink_id.commune_id.PROVINCE_ID',
    'installation_starlink_id.zone_id',
    'installation_starlink_id.zone_id.COMMUNE_ID',
    'installation_starlink_id.zone_id.COMMUNE_ID.PROVINCE_ID',
    'installation_starlink_id.colline_id',
    'installation_starlink_id.colline_id.ZONE_ID',
    'installation_starlink_id.colline_id.ZONE_ID.COMMUNE_ID',
    'installation_starlink_id.colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        ]