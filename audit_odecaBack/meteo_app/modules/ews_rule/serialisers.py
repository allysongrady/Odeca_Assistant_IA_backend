from rest_framework import serializers
from .models import *
from meteo_app.modules.ews_parameter.serialisers import ews_parameter_serializer
from meteo_app.modules.ews_severity.serialisers import ews_severity_serializer
from meteo_app.modules.syst_provinces.serialisers import syst_provinces_serializer
from meteo_app.modules.meteo_weather_stationmeteo.serialisers import meteo_weather_stationmeteo_serializer

class ews_rule_read_serializer(serializers.ModelSerializer):
    parameter_id = ews_parameter_serializer(read_only=True)
    severity_id = ews_severity_serializer(read_only=True)
    province_id = syst_provinces_serializer(read_only=True)
    station = meteo_weather_stationmeteo_serializer(read_only=True)

    class Meta:
        model = ews_rule
        fields = "__all__"

class insert_ews_rule_write_serializer(serializers.ModelSerializer):
    class Meta:
        model = ews_rule
        fields = "__all__"

