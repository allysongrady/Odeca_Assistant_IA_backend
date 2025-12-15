from rest_framework import serializers
from .models import commercial_stock_in
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.commercial_catalogue_produit.serialisers import J_commercial_catalogue_produitSerializers
from station_app.modules.commercial_boutique.serialisers import J_commercial_boutiqueSerializers

class J_commercial_stock_inSerializers(FlexFieldsModelSerializer):
    boutique_id = serializers.PrimaryKeyRelatedField(read_only=True)
    produit_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_stock_in
        fields="__all__"
        
        expandable_fields = {
          'boutique_id': J_commercial_boutiqueSerializers,
          'produit_id': J_commercial_catalogue_produitSerializers,
 
          }

class I_commercial_stock_inSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_stock_in
        fields="__all__"