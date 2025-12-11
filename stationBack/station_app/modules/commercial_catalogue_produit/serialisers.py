from rest_framework import serializers
from .models import commercial_catalogue_produit
from rest_flex_fields import FlexFieldsModelSerializer

from station_app.modules.commercial_produit_categorie.serialisers import I_commercial_produit_categorieSerializers


class J_commercial_catalogue_produitSerializers(FlexFieldsModelSerializer):
    categorie_id = serializers.PrimaryKeyRelatedField(read_only=True)
    unite_vente_id = serializers.PrimaryKeyRelatedField(read_only=True)
    sous_categorie_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_catalogue_produit
        fields="__all__"
        
        expandable_fields = {
          'categorie_id': I_commercial_produit_categorieSerializers,
 
          }

class I_commercial_catalogue_produitSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_catalogue_produit
        fields="__all__"