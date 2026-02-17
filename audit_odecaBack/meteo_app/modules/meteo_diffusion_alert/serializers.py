# serializers.py
from rest_framework import serializers

from meteo_app.modules.meteo_diffusion_acteurs.serializers import MeteoDiffusionActeursSerializer
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from meteo_app.modules.meteo_alert.serializers import MeteoAlertSerializer
from meteo_app.modules.meteo_diffusion_canal.serializers import MeteoDiffusionCanalSerializer
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2

from .models import MeteoDiffusionAlert


class MeteoDiffusionAlertSerializer(FlexFieldsModelSerializer):
    alert_id = serializers.PrimaryKeyRelatedField(read_only=True)
    canal_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = MeteoDiffusionAlert
        fields = "__all__"
        expandable_fields = {
            'alert_id': MeteoAlertSerializer,
            'canal_id': MeteoDiffusionCanalSerializer,
            'user_id': I_AdminUserSerializer2,
            'cible_id': MeteoDiffusionActeursSerializer,
        }


class insertMeteoDiffusionAlertSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoDiffusionAlert
        fields = "__all__"
