"""
    Author: franssen <franssen@mediabox.bi>
    description: Serializers pour les hôpitaux et CDS
    Date: 2026-02-13
"""
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoHopitalCds


class MeteoHopitalCdsSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoHopitalCds
        fields = "__all__"


class InsertMeteoHopitalCdsSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoHopitalCds
        fields = "__all__"


class MeteoHopitalCdsSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées"""
    class Meta:
        model = MeteoHopitalCds
        fields = ['id', 'nom_fosa', 'province_id', 'commune_id', 'lat', 'lon']
