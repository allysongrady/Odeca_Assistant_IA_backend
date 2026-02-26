from rest_framework import serializers
from .models import StarlinkInstallationNiveauSignal


class I_StarlinkInstallationNiveauSignalSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkInstallationNiveauSignal
        fields = "__all__"