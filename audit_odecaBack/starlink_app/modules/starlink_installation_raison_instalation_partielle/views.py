from .serialisers import *
from .models import starlink_installation_raison_instalation_partielle
from rest_flex_fields.views import FlexFieldsModelViewSet
# from .filters import starlink_installation_technicienFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installation_raison_instalation_partielleAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_installation_raison_instalation_partielle.objects.all().order_by('-starlink_installation_raison_insta_partielle_id')
    serializer_class_read = J_StarlinkInstallationRaisonInstalationPartielleSerializer
    serializer_class_write = I_StarlinkInstallationRaisonInstalationPartielleSerializer

    filterset_fields = [
      'starlink_installation_id',
      'starlink_installation_id__province_id',
      'starlink_installation_id__commune_id',
      'starlink_installation_id__zone_id',
      'starlink_installation_id__colline_id',
      'starlink_installation_id__type_kit_id',
      'starlink_installation_id__type_abonnement_id',
      'starlink_installation_id__id_secteur_activite',
      'id_raison_insta_partielle',
    ]
    permit_list_expands = [
      'starlink_installation_id',
      'starlink_installation_id.province_id',
      'starlink_installation_id.commune_id',
      'starlink_installation_id.zone_id',
      'starlink_installation_id.colline_id',
      'starlink_installation_id.type_kit_id',
      'starlink_installation_id.type_abonnement_id',
      'starlink_installation_id.id_secteur_activite',
      'id_raison_insta_partielle',
    ]

    search_fields = [
      'starlink_installation_id__nom_client',
      'starlink_installation_id__code_client',
      'starlink_installation_id__personne_contact',
      'starlink_installation_id__telephone',
      'starlink_installation_id__adresse_email',
      'starlink_installation_id__site',
      'starlink_installation_id__adresse_site',
      'starlink_installation_id__type_kit_id__nom',
      'starlink_installation_id__type_kit_id__image',
      'starlink_installation_id__type_abonnement_id__description',
      'starlink_installation_id__numero_kit',
      'starlink_installation_id__probleme',
      'starlink_installation_id__solution',
      'starlink_installation_id__element_restant',
      'starlink_installation_id__nom_representant',
      'starlink_installation_id__fonction_representant',
      'starlink_installation_id__id_secteur_activite__secteur_activite',
      'starlink_installation_id__autre_secteur_activite',
      'id_raison_insta_partielle__desc_raison',
    ]