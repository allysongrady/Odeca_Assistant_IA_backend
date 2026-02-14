"""
    Author: franssen <franssen@mediabox.bi>
    description: Serializers pour les infrastructures électriques
    Date: 2026-02-13
"""
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoElectricite


class MeteoElectriciteSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoElectricite
        fields = "__all__"


class InsertMeteoElectriciteSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoElectricite
        fields = "__all__"


class MeteoElectriciteSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées"""
    class Meta:
        model = MeteoElectricite
        fields = ['id_infrastructure', 'code_infrastructure', 'nom_infrastructure', 'type_infrastructure', 'source_energie', 'capacite_mw', 'etat_infrastructure', 'status']
