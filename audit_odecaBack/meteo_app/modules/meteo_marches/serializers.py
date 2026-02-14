"""
    Author: franssen <franssen@mediabox.bi>
    description: Serializers pour les marchés
    Date: 2026-02-13
"""
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoMarches


class MeteoMarchesSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoMarches
        fields = "__all__"


class InsertMeteoMarchesSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoMarches
        fields = "__all__"


class MeteoMarchesSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées"""
    class Meta:
        model = MeteoMarches
        fields = ['marche_id', 'description', 'status', 'latitude', 'longitude', 'province_id', 'commune_id']
