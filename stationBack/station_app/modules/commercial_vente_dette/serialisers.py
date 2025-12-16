from rest_framework import serializers
from .models import commercial_vente_dette
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.commercial_vente.serialisers import J_commercial_venteSerializers

class J_commercial_vente_detteSerializers(FlexFieldsModelSerializer):
    vente_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_vente_dette
        fields="__all__"
        
        expandable_fields = {
          'vente_id': J_commercial_venteSerializers,
       
          }

class I_commercial_vente_detteSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_vente_dette
        fields="__all__"