from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import MissionLogistique
from nyakiriza_app.modules.logistique_vehicule.serialisers import LogistiqueVehiculeSerializer
from nyakiriza_app.modules.logistique_chauffeur.serialisers import LogistiqueChauffeurSerializer
from nyakiriza_app.modules.mission_equipements_transportes.serialisers import MissionEquipementsTransportesSerializer


class MissionLogistiqueSerializer(FlexFieldsModelSerializer):
    vehicule_id = serializers.PrimaryKeyRelatedField(read_only=True)
    chauffeur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = MissionLogistique
        fields = '__all__'
        expandable_fields = {
            'vehicule_id': (LogistiqueVehiculeSerializer, {}),
            'chauffeur_id': (LogistiqueChauffeurSerializer, {}),
            'equipements_transportes': (MissionEquipementsTransportesSerializer, {'many': True}),
        }


class InsertMissionLogistiqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = MissionLogistique
        fields = '__all__'
