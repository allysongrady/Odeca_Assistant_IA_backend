from rest_framework import serializers
from .models import starlink_installation_raisons_insta_partielle


class I_StarlinkInstallationRaisonsInstaPartielleSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_installation_raisons_insta_partielle
        fields = '__all__'