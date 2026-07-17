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
                transport_instances = []
                for item in equipements_transportes:
                    # Validate each item
                    serializer = InsertMissionEquipementsTransportesSerializer(data=item)
                    serializer.is_valid(raise_exception=True)
                    # Create model instance without saving, using validated_data
                    validated_data = serializer.validated_data
                    transport_instance = MissionEquipementsTransportes(
                        mission_logistique_id=mission,
                        type_equipement_id=validated_data['type_equipement_id'],
                        kit_number=validated_data.get('kit_number'),
                        quantite=validated_data['quantite'],
                    )
                    transport_instances.append(transport_instance)
                
                # Bulk create
                MissionEquipementsTransportes.objects.bulk_create(transport_instances)
            
            # 4. Return the created mission with expanded data
            read_serializer = MissionLogistiqueSerializer(mission, context=self.get_serializer_context())
            return Response(read_serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        with transaction.atomic():
            # 1. Get the existing mission
            instance = self.get_object()
            
            # 2. Extract data
            mission_data = request.data.copy()
            equipements_transportes = mission_data.pop('equipements_transportes', None)
            
            # 3. Update MissionLogistique
            mission_serializer = InsertMissionLogistiqueSerializer(instance, data=mission_data, partial=kwargs.get('partial', False))
            mission_serializer.is_valid(raise_exception=True)
            mission = mission_serializer.save()
            
            # 4. Handle equipements_transportes if provided
            if equipements_transportes is not None:
                # Delete existing equipements
                instance.equipements_transportes.all().delete()
                
                # Create new ones
                if equipements_transportes:
                    transport_instances = []
                    for item in equipements_transportes:
                        serializer = InsertMissionEquipementsTransportesSerializer(data=item)
                        serializer.is_valid(raise_exception=True)
                        validated_data = serializer.validated_data
                        transport_instance = MissionEquipementsTransportes(
                            mission_logistique_id=mission,
                            type_equipement_id=validated_data['type_equipement_id'],
                            kit_number=validated_data.get('kit_number'),
                            quantite=validated_data['quantite'],
                        )
                        transport_instances.append(transport_instance)
                    
                    MissionEquipementsTransportes.objects.bulk_create(transport_instances)
            
            # 5. Return updated mission
            read_serializer = MissionLogistiqueSerializer(mission, context=self.get_serializer_context())
            return Response(read_serializer.data)
