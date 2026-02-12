# serializers_meteo_observation.py

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoWeatherStationObservation


class J_MeteoWeatherStationObservationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoWeatherStationObservation
        fields = "__all__"

class I_MeteoWeatherStationObservationSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = MeteoWeatherStationObservation
        fields = "__all__"