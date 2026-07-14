from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import MissionEquipementsTransportes
from nyakiriza_app.modules.mission_logistique.serialisers import MissionLogistiqueSerializer
from nyakiriza_app.modules.equipements.serialisers import J_equipementsSerializer


class MissionEquipementsTransportesSerializer(FlexFieldsModelSerializer):
    mission_logistique_id = serializers.PrimaryKeyRelatedField(read_only=True)
    equipement_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = MissionEquipementsTransportes
        fields = '__all__'
        expandable_fields = {
            'mission_logistique_id': MissionLogistiqueSerializer,
            'equipement_id': J_equipementsSerializer,
        }


class InsertMissionEquipementsTransportesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MissionEquipementsTransportes
        fields = '__all__'
