from rest_framework import serializers
from .models import commercial_vente
from rest_flex_fields import FlexFieldsModelSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2
from station_app.modules.commercial_boutique.serialisers import J_commercial_boutiqueSerializers


class J_commercial_venteSerializers(FlexFieldsModelSerializer):
    boutique_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_vente
        fields="__all__"
        
        expandable_fields = {
          'boutique_id': J_commercial_boutiqueSerializers,
          'user_id': J_AdminUserSerializer2,
 
          }

class I_commercial_venteSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_vente
        fields="__all__"