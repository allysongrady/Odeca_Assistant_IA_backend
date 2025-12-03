from rest_framework import serializers
from .models import station_citerne_capteur
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.station_citerne.serialisers import J_station_citerneSerializers
from station_app.modules.syst_capteur.serialisers import J_syst_capteurSerializers


class J_station_citerne_capteurSerializers(FlexFieldsModelSerializer):
    citerne_id = serializers.PrimaryKeyRelatedField(read_only=True)
    capteur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=station_citerne_capteur
        fields="__all__"
        expandable_fields = {
          'citerne_id': J_station_citerneSerializers,
          'capteur_id': J_syst_capteurSerializers,
          }

class I_station_citerne_capteurSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_citerne_capteur
        fields="__all__"