from .serialisers import *
from .models import starlink_installation_equipement_kit
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installation_equipement_kitAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_installation_equipement_kit.objects.all().order_by('-starlink_installation_equipement_kit_id')
    serializer_class_read = J_StarlinkInstallationEquipementKitSerializer
    serializer_class_write = I_StarlinkInstallationEquipementKitSerializer

    filterset_fields = [
      'installation_starlink_id',
      'installation_starlink_id__province_id',
      'installation_starlink_id__commune_id',
      'installation_starlink_id__zone_id',
      'installation_starlink_id__colline_id',
      'installation_starlink_id__type_kit_id',
      'installation_starlink_id__type_abonnement_id',
      'installation_starlink_id__id_secteur_activite',
      'id_equipement',
    ]
    
    permit_list_expands = [
      'installation_starlink_id',
      'installation_starlink_id.province_id',
      'installation_starlink_id.commune_id',
      'installation_starlink_id.zone_id',
      'installation_starlink_id.colline_id',
      'installation_starlink_id.type_kit_id',
      'installation_starlink_id.type_abonnement_id',
      'installation_starlink_id.id_secteur_activite',
      'id_equipement',
    ]
    
    search_fields = [
      'installation_starlink_id__nom_client',
      'installation_starlink_id__code_client',
      'installation_starlink_id__personne_contact',
      'installation_starlink_id__telephone',
      'installation_starlink_id__adresse_email',
      'installation_starlink_id__site',
      'installation_starlink_id__adresse_site',
      'installation_starlink_id__province_id__PROVINCE_NAME',
      'installation_starlink_id__type_kit_id__nom',
      'installation_starlink_id__type_abonnement_id__description',
      'installation_starlink_id__numero_kit',
      'installation_starlink_id__probleme',
      'installation_starlink_id__solution',
      'installation_starlink_id__element_restant',
      'installation_starlink_id__nom_representant',
      'installation_starlink_id__fonction_representant',
      'installation_starlink_id__id_secteur_activite__secteur_activite',
      'id_equipement__desc_equipement',
    ]