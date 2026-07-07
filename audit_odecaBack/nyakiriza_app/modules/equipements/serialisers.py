from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import equipements
from nyakiriza_app.serialisers import (
    TypeEquipementSerializer,
    StatutEquipementSerializer
)
from nyakiriza_app.modules.entrepots.serializers import EntrepotSerializer
from nyakiriza_app.modules.project.serialisers import J_projectSerializer


class J_equipementsSerializer(FlexFieldsModelSerializer):
    type_equipement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)
    entrepot_id = serializers.PrimaryKeyRelatedField(read_only=True)
    projet_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = equipements
        fields = '__all__'
        expandable_fields = {
            'type_equipement_id': TypeEquipementSerializer,
            'statut_id': StatutEquipementSerializer,
            'entrepot_id': EntrepotSerializer,
            'projet_id': J_projectSerializer,
        }


class I_equipementsSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = equipements
        fields = '__all__'
