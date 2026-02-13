"""
    Author: franssen <franssen@mediabox.bi>
    description: Table parent : Statuts des stations
    Date: 2026-02-13
"""

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoStatut


class MeteoStatutSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoStatut
        fields = "__all__"


class InsertMeteoStatutSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoStatut
        fields = "__all__"