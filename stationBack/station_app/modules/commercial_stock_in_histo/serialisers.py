from rest_framework import serializers
from station_app.modules.commercial_commande_achat.serialisers import J_commercial_commande_achatSerializers
from .models import commercial_stock_in_histo
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.syst_produit.serialisers import I_syst_produitSerializers
from station_app.modules.commercial_boutique.serialisers import J_commercial_boutiqueSerializers
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2
from station_app.modules.commercial_catalogue_produit.serialisers import J_commercial_catalogue_produitSerializers



class J_commercial_stock_in_histoSerializers(FlexFieldsModelSerializer):
    boutique_id = serializers.PrimaryKeyRelatedField(read_only=True)
    produit_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)
    commande_achat_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=commercial_stock_in_histo
        fields="__all__"
        
        expandable_fields = {
          'boutique_id': J_commercial_boutiqueSerializers,
          'produit_id': J_commercial_catalogue_produitSerializers,
          'user_id': J_AdminUserSerializer2,
          'commande_achat_id': J_commercial_commande_achatSerializers
          }

class I_commercial_stock_in_histoSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_stock_in_histo
        fields="__all__"