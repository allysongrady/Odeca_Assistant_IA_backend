from rest_framework import serializers
from .models import commercial_produit_sous_categorie
from rest_flex_fields import FlexFieldsModelSerializer

from station_app.modules.commercial_produit_categorie.serialisers import I_commercial_produit_categorieSerializers


class J_commercial_produit_sous_categorieSerializers(FlexFieldsModelSerializer):
    categorie_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_produit_sous_categorie
        fields="__all__"
        
        expandable_fields = {
          'categorie_id': I_commercial_produit_categorieSerializers,
 
          }

class I_commercial_produit_sous_categorieSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_produit_sous_categorie
        fields="__all__"