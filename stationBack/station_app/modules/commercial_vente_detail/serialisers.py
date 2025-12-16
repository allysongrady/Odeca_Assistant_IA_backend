from rest_framework import serializers
from .models import commercial_vente_detail
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.commercial_vente.serialisers import J_commercial_venteSerializers
from station_app.modules.commercial_catalogue_produit.serialisers import J_commercial_catalogue_produitSerializers


class J_commercial_vente_detailSerializers(FlexFieldsModelSerializer):
    vente_id = serializers.PrimaryKeyRelatedField(read_only=True)
    produit_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_vente_detail
        fields="__all__"
        
        expandable_fields = {
          'vente_id': J_commercial_venteSerializers,
          'produit_id': J_commercial_catalogue_produitSerializers,
 
          }

class I_commercial_vente_detailSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_vente_detail
        fields="__all__"