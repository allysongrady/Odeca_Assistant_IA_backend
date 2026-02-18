"""
    Author: Kiro AI
    description: Serializers pour Statut Alert
    Date: 2026-02-18
"""

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoStatutAlert


class MeteoStatutAlertSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoStatutAlert
        fields = "__all__"


class InsertMeteoStatutAlertSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoStatutAlert
        fields = "__all__"
