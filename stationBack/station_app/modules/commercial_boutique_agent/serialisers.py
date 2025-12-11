from rest_framework import serializers
from .models import commercial_boutique_agent
from rest_flex_fields import FlexFieldsModelSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2
from station_app.modules.commercial_boutique.serialisers import J_commercial_boutiqueSerializers


class J_commercial_boutique_agentSerializers(FlexFieldsModelSerializer):
    id_boutique = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=commercial_boutique_agent
        fields="__all__"
        
        expandable_fields = {
          'id_boutique': J_commercial_boutiqueSerializers,
          'user_id': J_AdminUserSerializer2,
 
          }

class I_commercial_boutique_agentSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_boutique_agent
        fields="__all__"