from rest_framework import serializers
from .models import station_citerne_stock_entree
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.station_citerne.serialisers import J_station_citerneSerializers
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2
from station_app.modules.station_fournisseur.serialisers import J_station_fournisseurSerializers


class J_station_citerne_stock_entreeSerializers(FlexFieldsModelSerializer):
    citerne_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)
    fournisseur_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=station_citerne_stock_entree
        fields="__all__"
        
        expandable_fields = {
          'citerne_id': J_station_citerneSerializers,
          'user_id': J_AdminUserSerializer2,
          'fournisseur_id': J_station_fournisseurSerializers,
          }

class I_station_citerne_stock_entreeSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_citerne_stock_entree
        fields="__all__"