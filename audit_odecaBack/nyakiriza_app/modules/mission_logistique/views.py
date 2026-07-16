from django.db import transaction
from rest_framework import status
from rest_framework.response import Response
from .serialisers import MissionLogistiqueSerializer, InsertMissionLogistiqueSerializer
from .models import MissionLogistique
from nyakiriza_app.modules.mission_equipements_transportes.models import MissionEquipementsTransportes
from nyakiriza_app.modules.mission_equipements_transportes.serialisers import InsertMissionEquipementsTransportesSerializer
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin


class MissionLogistiqueAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MissionLogistique.objects.select_related("vehicule_id", "chauffeur_id").all().order_by("-created_at")
    serializer_class_read = MissionLogistiqueSerializer
    serializer_class_write = InsertMissionLogistiqueSerializer
    filterset_fields = [
        'vehicule_id',
        'chauffeur_id',
    ]
    permit_list_expands = [
        'vehicule_id',
        'chauffeur_id',
        'equipements_transportes',
        ]
    search_fields = []

    def create(self, request, *args, **kwargs):
        with transaction.atomic():
            # 1. Extract mission logistique data from request
            mission_data = request.data.copy()
            equipements_transportes = mission_data.pop('equipements_transportes', [])
            
            # 2. Create MissionLogistique
            mission_serializer = InsertMissionLogistiqueSerializer(data=mission_data)
            mission_serializer.is_valid(raise_exception=True)
            mission = mission_serializer.save()
            
            # 3. Prepare and create MissionEquipementsTransportes in bulk
            if equipements_transportes:
                for item in equipements_transportes:
                    item['mission_logistique_id'] = mission.mission_logistique_id
                
                # Validate each equipement transport
                transport_serializers = [
                    InsertMissionEquipementsTransportesSerializer(data=item)
                    for item in equipements_transportes
                ]
                for serializer in transport_serializers:
                    serializer.is_valid(raise_exception=True)
                
                # Bulk create
                MissionEquipementsTransportes.objects.bulk_create([
                    serializer.save() for serializer in transport_serializers
                ])
            
            # 4. Return the created mission with expanded data
            read_serializer = MissionLogistiqueSerializer(mission, context=self.get_serializer_context())
            return Response(read_serializer.data, status=status.HTTP_201_CREATED)
