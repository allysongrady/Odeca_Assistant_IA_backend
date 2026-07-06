from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import Equipement, StatutEquipement, TypeEquipement, TypeMouvement


class TypeEquipementSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = TypeEquipement
        fields = "__all__"


class TypeMouvementSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = TypeMouvement
        fields = "__all__"


class StatutEquipementSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = StatutEquipement
        fields = "__all__"


class EquipementSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = Equipement
        fields = "__all__"
        read_only_fields = ("date_creation", "date_modification")
