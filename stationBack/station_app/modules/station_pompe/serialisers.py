from rest_framework import serializers
from .models import station_pompe
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.station_citerne.serialisers import J_station_citerneSerializers
from gestionUtilisateur.modules.admin_user.serialisers import J_AdminUserSerializer2


class J_station_pompeSerializers(FlexFieldsModelSerializer):
    citerne_id = serializers.PrimaryKeyRelatedField(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=station_pompe
        fields="__all__"
        expandable_fields = {
          'citerne_id': J_station_citerneSerializers,
          'user_id': J_AdminUserSerializer2,
          }

class I_station_pompeSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=station_pompe
        fields="__all__"