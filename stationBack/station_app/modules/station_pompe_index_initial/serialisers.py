from rest_framework import serializers
from .models import station_pompe_index_initial
from rest_flex_fields import FlexFieldsModelSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2
from station_app.modules.station_affectation.serialisers import J_station_affectationSerializers

class J_station_pompe_index_initialSerializers(FlexFieldsModelSerializer):
    affectation_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=station_pompe_index_initial
        fields="__all__"
        expandable_fields = {
          'affectation_id': J_station_affectationSerializers,
          'user_id': J_AdminUserSerializer2,
          }

class I_station_pompe_index_initialSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_pompe_index_initial
        fields="__all__"