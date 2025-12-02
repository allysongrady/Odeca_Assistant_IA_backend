from rest_framework import serializers
from .models import syst_capteur
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.station_station.serialisers import I_station_stationSerializers


class J_syst_capteurSerializers(FlexFieldsModelSerializer):
    statut_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=syst_capteur
        fields="__all__"
        expandable_fields = {
          'statut_id': I_station_stationSerializers,
          }

class I_syst_capteurSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=syst_capteur
        fields="__all__"