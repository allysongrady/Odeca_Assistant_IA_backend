from rest_framework import serializers
from .models import commercial_commande_achat
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.station_fournisseur.serialisers import J_station_fournisseurSerializers



class J_commercial_commande_achatSerializers(FlexFieldsModelSerializer):
    fournisseur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=commercial_commande_achat
        fields="__all__"
        
        expandable_fields = {
          'fournisseur_id': J_station_fournisseurSerializers,
          }

class I_commercial_commande_achatSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_commande_achat
        fields="__all__"