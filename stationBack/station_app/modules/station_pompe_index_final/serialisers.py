from rest_framework import serializers
from .models import station_pompe_index_final
from rest_flex_fields import FlexFieldsModelSerializer
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2
from station_app.modules.station_pompe_index_initial.serialisers import J_station_pompe_index_initialSerializers

class J_station_pompe_index_finalSerializers(FlexFieldsModelSerializer):
    index_initial_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model=station_pompe_index_final
        fields="__all__"
        expandable_fields = {
          'index_initial_id': J_station_pompe_index_initialSerializers,
          'user_id': J_AdminUserSerializer2,
          }

class I_station_pompe_index_finalSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_pompe_index_final
        fields="__all__"