from rest_framework import serializers
from .models import StarlinkInstallationEquipement


class I_StarlinkInstallationEquipementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkInstallationEquipement
        fields = "__all__"