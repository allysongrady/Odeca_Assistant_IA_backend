from rest_framework import serializers
from .models import *

class meteo_weather_stationmeteo_serializer(serializers.ModelSerializer):
    class Meta:
        model = meteo_weather_stationmeteo
        fields = "__all__"

