from rest_framework import serializers
from .models import commercial_commande_achat_produit
from rest_flex_fields import FlexFieldsModelSerializer

from station_app.modules.commercial_commande_achat.serialisers import J_commercial_commande_achatSerializers
from station_app.modules.commercial_catalogue_produit.serialisers import J_commercial_catalogue_produitSerializers


class J_commercial_commande_achat_produitSerializers(FlexFieldsModelSerializer):
    produit_id = serializers.PrimaryKeyRelatedField(read_only=True)
    commande_achat_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_commande_achat_produit
        fields="__all__"
        
        expandable_fields = {
          'commande_achat_id': J_commercial_commande_achatSerializers,
          'produit_id': J_commercial_catalogue_produitSerializers,
 
          }

class I_commercial_commande_achat_produitSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_commande_achat_produit
        fields="__all__"