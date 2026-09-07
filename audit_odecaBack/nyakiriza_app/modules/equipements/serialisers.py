from rest_framework import serializers
from rest_flex_fields import FlexFieldsModelSerializer
from .models import equipements
from nyakiriza_app.serialisers import (
    TypeEquipementSerializer,
    StatutEquipementSerializer
)
from nyakiriza_app.modules.entrepots.serializers import EntrepotSerializer
from nyakiriza_app.modules.project.serialisers import J_projectSerializer
from starlink_app.modules.starlink_type_kit.serialisers import StarlinkTypeKitSerializer


class J_equipementsSerializer(FlexFieldsModelSerializer):
    type_equipement_id = serializers.PrimaryKeyRelatedField(read_only=True)
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)
    entrepot_id = serializers.PrimaryKeyRelatedField(read_only=True)
    projet_id = serializers.PrimaryKeyRelatedField(read_only=True)
    categorie_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = equipements
        fields = '__all__'
        expandable_fields = {
            'type_equipement_id': TypeEquipementSerializer,
            'statut_id': StatutEquipementSerializer,
            'entrepot_id': EntrepotSerializer,
            'projet_id': J_projectSerializer,
            'categorie_id': StarlinkTypeKitSerializer,
        }


class I_equipementsSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = equipements
        fields = '__all__'
