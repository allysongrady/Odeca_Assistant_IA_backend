from .serialisers import MissionEquipementsTransportesSerializer,InsertMissionEquipementsTransportesSerializer
from .models import MissionEquipementsTransportes
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

class MissionEquipementsTransportesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MissionEquipementsTransportes.objects.all().order_by()
    serializer_class_read = MissionEquipementsTransportesSerializer
    serializer_class_write = InsertMissionEquipementsTransportesSerializer
    filterset_fields = [
        'mission_logistique_id',
        'equipement_id',
    ]
    permit_list_expands = [
        "mission_logistique_id",
        "mission_logistique_id.vehicule_id",
        "mission_logistique_id.chauffeur_id",
        "equipement_id",
        "equipement_id.type_equipement_id",
        "equipement_id.statut_id",
        "equipement_id.entrepot_id",
        "equipement_id.projet_id",
        "equipement_id.entrepot_id.province_id",
        "equipement_id.entrepot_id.commune_id",
        "equipement_id.projet_id.client_id",
        "equipement_id.projet_id.bailleur_id",
        ]
    search_fields = []

