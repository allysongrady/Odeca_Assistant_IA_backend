from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoDiffusionAlertHistory
from gestionUtilisateur.modules.admin_user.serialisers import I_AdminUserSerializer2
from meteo_app.modules.meteo_diffusion_alert.serializers import MeteoDiffusionAlertSerializer


class MeteoDiffusionAlertHistorySerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoDiffusionAlertHistory
        fields = "__all__"
        expandable_fields = {
          'user_id': I_AdminUserSerializer2,
          'diffusion_alert_id':MeteoDiffusionAlertSerializer
        }

class InsertMeteoDiffusionAlertHistorySerializer(FlexFieldsModelSerializer):
    """Sérialiseur pour insertion historique diffusion"""

    class Meta:
        model = MeteoDiffusionAlertHistory
        fields = "__all__"
