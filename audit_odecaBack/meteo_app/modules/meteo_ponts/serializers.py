"""
    Author: franssen <franssen@mediabox.bi>
    description: Serializers pour les ponts
    Date: 2026-02-13
"""
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoPonts


class MeteoPontsSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoPonts
        fields = "__all__"


class InsertMeteoPontsSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoPonts
        fields = "__all__"


class MeteoPontsSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées"""
    class Meta:
        model = MeteoPonts
        fields = ['id_pont', 'code_pont', 'nom_pont', 'type_pont', 'riviere', 'etat_pont', 'status']
