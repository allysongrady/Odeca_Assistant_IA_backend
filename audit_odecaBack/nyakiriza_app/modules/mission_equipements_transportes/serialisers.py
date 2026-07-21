from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import MissionEquipementsTransportes
from nyakiriza_app.serialisers import TypeEquipementSerializer


class MissionEquipementsTransportesSerializer(FlexFieldsModelSerializer):
    mission_logistique_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_equipement_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = MissionEquipementsTransportes
        fields = '__all__'
        expandable_fields = {
            'mission_logistique_id': 'nyakiriza_app.modules.mission_logistique.serialisers.MissionLogistiqueSerializer',
            'type_equipement_id': TypeEquipementSerializer,
        }


class InsertMissionEquipementsTransportesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MissionEquipementsTransportes
        fields = '__all__'
        read_only_fields = ['mission_logistique_id']
