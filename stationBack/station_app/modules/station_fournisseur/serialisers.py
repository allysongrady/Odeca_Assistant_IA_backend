from rest_framework import serializers
from .models import station_fournisseur
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.syst_produit.serialisers import I_syst_produitSerializers
from station_app.modules.station_type_fournisseur.serialisers import I_station_type_fournisseurSerializers
from localisation_app.modules.syst_pays.serialisers import I_syst_paysSerializers

class J_station_fournisseurSerializers(FlexFieldsModelSerializer):
    produit_id = serializers.PrimaryKeyRelatedField(read_only=True)
    type_fournisseur_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=station_fournisseur
        fields="__all__"
        expandable_fields = {
          'type_fournisseur_id': I_station_type_fournisseurSerializers,
          'produit_id': I_syst_produitSerializers,
          'pays_id': I_syst_paysSerializers,
  
          }

class I_station_fournisseurSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_fournisseur
        fields="__all__"