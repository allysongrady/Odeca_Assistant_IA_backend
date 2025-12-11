from rest_framework import serializers
from .models import commercial_catalogue_produit
from rest_flex_fields import FlexFieldsModelSerializer

from station_app.modules.commercial_produit_categorie.serialisers import I_commercial_produit_categorieSerializers


from station_app.modules.commercial_produit_sous_categorie.serialisers import J_commercial_produit_sous_categorieSerializers
from station_app.modules.commercial_produit_unite_vente.serialisers import I_commercial_produit_unite_venteSerializers

class J_commercial_catalogue_produitSerializers(FlexFieldsModelSerializer):
    categorie_id = serializers.PrimaryKeyRelatedField(read_only=True)
    unite_vente_id = serializers.PrimaryKeyRelatedField(read_only=True)
    sous_categorie_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_catalogue_produit
        fields="__all__"
        
        expandable_fields = {
          'categorie_id': I_commercial_produit_categorieSerializers,
          'unite_vente_id': I_commercial_produit_unite_venteSerializers,
          'sous_categorie_id': J_commercial_produit_sous_categorieSerializers,
    
          }

class I_commercial_catalogue_produitSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_catalogue_produit
        fields="__all__"