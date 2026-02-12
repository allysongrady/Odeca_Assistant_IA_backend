# serializers_meteo_incident.py
from meteo_app.modules.meteo_alert_interne.serializers import MeteoAlertInterneSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoIncident


class MeteoIncidentSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoIncident
        fields = "__all__"
        expandable_fields = {
          'user_id': J_AdminUserSerializer2,
          'id_alert': MeteoAlertInterneSerializer,
        }


class InsertMeteoIncidentSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoIncident
        fields = "__all__"