from rest_framework import serializers
from .models import station_prix_produit_historique
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.syst_produit.serialisers import I_syst_produitSerializers
from station_app.modules.station_station.serialisers import I_station_stationSerializers
from station_app.modules.station_devise.serialisers import I_station_deviseSerializers

class J_station_prix_produit_historiqueSerializers(FlexFieldsModelSerializer):
    produit_id = serializers.PrimaryKeyRelatedField(read_only=True)
    station_id = serializers.PrimaryKeyRelatedField(read_only=True)
    devise_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=station_prix_produit_historique
        fields="__all__"
        expandable_fields = {
          'station_id': I_station_stationSerializers,
          'produit_id': I_syst_produitSerializers,
          'devise_id': I_station_deviseSerializers,
          }

class I_station_prix_produit_historiqueSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_prix_produit_historique
        fields="__all__"