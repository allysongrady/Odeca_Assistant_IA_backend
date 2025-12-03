from rest_framework import serializers
from .models import station_citerne
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.station_station.serialisers import I_station_stationSerializers
from station_app.modules.syst_produit.serialisers import I_syst_produitSerializers


class J_station_citerneSerializers(FlexFieldsModelSerializer):
    produit_id = serializers.PrimaryKeyRelatedField(read_only=True)
    station_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=station_citerne
        fields="__all__"
        expandable_fields = {
          'station_id': I_station_stationSerializers,
          'produit_id': I_syst_produitSerializers,
          }

class I_station_citerneSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_citerne
        fields="__all__"