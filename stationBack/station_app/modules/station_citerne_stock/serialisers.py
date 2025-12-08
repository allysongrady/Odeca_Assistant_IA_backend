from rest_framework import serializers
from .models import station_citerne_stock
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.station_citerne.serialisers import J_station_citerneSerializers


class J_station_citerne_stockSerializers(FlexFieldsModelSerializer):
    citerne_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=station_citerne_stock
        fields="__all__"
        
        expandable_fields = {
          'citerne_id': J_station_citerneSerializers,
          }

class I_station_citerne_stockSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_citerne_stock
        fields="__all__"