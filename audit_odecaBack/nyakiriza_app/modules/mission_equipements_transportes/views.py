from .serialisers import MissionEquipementsTransportesSerializer, InsertMissionEquipementsTransportesSerializer
from .models import MissionEquipementsTransportes
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

class MissionEquipementsTransportesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MissionEquipementsTransportes.objects.select_related("mission_logistique_id", "type_equipement_id").all().order_by("mission_equipement_id")
    serializer_class_read = MissionEquipementsTransportesSerializer
    serializer_class_write = InsertMissionEquipementsTransportesSerializer
    filterset_fields = [
        'mission_logistique_id',
        'type_equipement_id',
    ]
    permit_list_expands = [
        "mission_logistique_id",
        "mission_logistique_id.vehicule_id",
        "mission_logistique_id.chauffeur_id",
        "type_equipement_id",
        ]
    search_fields = []

