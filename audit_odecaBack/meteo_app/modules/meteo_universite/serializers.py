"""
    Author: franssen <franssen@mediabox.bi>
    description: Serializers pour les universités
    Date: 2026-02-13
"""
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoUniversite


class MeteoUniversiteSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoUniversite
        fields = "__all__"


class InsertMeteoUniversiteSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoUniversite
        fields = "__all__"


class MeteoUniversiteSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées"""
    class Meta:
        model = MeteoUniversite
        fields = ['id_universite', 'code_universite', 'nom_universite', 'sigle', 'type_etablissement', 'secteur', 'status']
