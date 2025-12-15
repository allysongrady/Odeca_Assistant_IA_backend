from rest_framework import serializers
from .models import commercial_commande_achat_depense
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.commercial_commande_achat.serialisers import J_commercial_commande_achatSerializers
from station_app.modules.station_devise.serialisers import I_station_deviseSerializers
from station_app.modules.commercial_commande_acha_type_depense.serialisers import I_commercial_commande_acha_type_depenseSerializers


class J_commercial_commande_achat_depenseSerializers(FlexFieldsModelSerializer):
    devise_id = serializers.PrimaryKeyRelatedField(read_only=True)
    commande_achat_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_depense_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_commande_achat_depense
        fields="__all__"
        
        expandable_fields = {
          'commande_achat_id': J_commercial_commande_achatSerializers,
          'devise_id': I_station_deviseSerializers,
          'type_depense_id': I_commercial_commande_acha_type_depenseSerializers,
 
          }
       
            

class I_commercial_commande_achat_depenseSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_commande_achat_depense
        fields="__all__"