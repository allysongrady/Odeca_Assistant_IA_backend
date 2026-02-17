from rest_framework import serializers
from .models import OdkConfirmationJson

class OdkConfirmationJsonSerializer(serializers.ModelSerializer):
    class Meta:
        model = OdkConfirmationJson
        fields = "__all__"
        read_only_fields = ("id_json", "date_insertion")
