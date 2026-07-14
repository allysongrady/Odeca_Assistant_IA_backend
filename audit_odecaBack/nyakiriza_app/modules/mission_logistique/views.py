from .serialisers import MissionLogistiqueSerializer,InsertMissionLogistiqueSerializer
from .models import MissionLogistique
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

class MissionLogistiqueAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MissionLogistique.objects.all().order_by()
    serializer_class_read = MissionLogistiqueSerializer
    serializer_class_write = InsertMissionLogistiqueSerializer
    filterset_fields = [
        'vehicule_id',
        'chauffeur_id',
    ]
    permit_list_expands = [
        'vehicule_id',
        'chauffeur_id',
        ]
    search_fields = []
