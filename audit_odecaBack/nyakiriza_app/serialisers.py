from rest_framework import serializers

from .models import Equipement, StatutEquipement, TypeEquipement


class TypeEquipementSerializer(serializers.ModelSerializer):
    class Meta:
        model = TypeEquipement
        fields = "__all__"


class StatutEquipementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StatutEquipement
        fields = "__all__"


class EquipementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipement
        fields = "__all__"
        read_only_fields = ("date_creation", "date_modification")
