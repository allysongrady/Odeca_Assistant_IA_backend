from rest_framework import serializers
from .models import OdkConfirmationTerrainTraite

class OdkConfirmationTerrainTraiteSerializer(serializers.ModelSerializer):
    class Meta:
        model = OdkConfirmationTerrainTraite
        fields = "__all__"
        read_only_fields = ("id", "date_insertion")