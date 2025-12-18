from .models import syst_societe_config_monnaie
from rest_flex_fields import FlexFieldsModelSerializer
from rest_framework import serializers
from station_app.modules.station_devise.serialisers import I_station_deviseSerializers

class I_syst_societe_config_monnaieSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=syst_societe_config_monnaie
        fields="__all__"
        
class J_syst_societe_config_monnaieSerializers(FlexFieldsModelSerializer):
    devise_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=syst_societe_config_monnaie
        fields="__all__"
        expandable_fields = {
          'devise_id': I_station_deviseSerializers,
   
          }