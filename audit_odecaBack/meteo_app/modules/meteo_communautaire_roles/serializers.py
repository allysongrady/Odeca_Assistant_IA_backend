# serializers_meteo_communautaire_roles.py

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoCommunautaireRole


class MeteoCommunautaireRoleSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoCommunautaireRole
        fields = "__all__"
        

class InsertMeteoCommunautaireRoleSerializer(FlexFieldsModelSerializer):
    """Sérialiseur pour l'insertion des rôles communautaires EWS"""

    class Meta:
        model = MeteoCommunautaireRole
        fields = "__all__"
