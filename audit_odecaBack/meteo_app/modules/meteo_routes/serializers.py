"""
    Author: franssen <franssen@mediabox.bi>
    description: Serializers pour les routes
    Date: 2026-02-13
"""
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoRoutes


class MeteoRoutesSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoRoutes
        fields = "__all__"


class InsertMeteoRoutesSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoRoutes
        fields = "__all__"


class MeteoRoutesSummarySerializer(FlexFieldsModelSerializer):
    """Serializer pour les vues résumées"""
    class Meta:
        model = MeteoRoutes
        fields = ['id_route', 'code_route', 'nom_route', 'type_route', 'longueur_km', 'etat_route', 'status']
