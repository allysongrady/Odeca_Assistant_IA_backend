# serializers_meteo_incident.py
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2
from meteo_app.modules.meteo_weather_stationmeteo.serializers import MeteoWeatherStationMeteoSerializer
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoIncident


class MeteoIncidentSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoIncident
        fields = "__all__"
        expandable_fields = {
          'station_id': MeteoWeatherStationMeteoSerializer,
          'user_id': J_AdminUserSerializer2,
        }


class InsertMeteoIncidentSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoIncident
        fields = "__all__"