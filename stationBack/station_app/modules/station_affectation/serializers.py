from gestionUtilisateur.modules.admin_user.serialisers import CustomTokenObtainPairSerializer
from .models import station_affectation
from rest_flex_fields import FlexFieldsModelSerializer
from rest_framework import serializers
from station_app.modules.station_pompe.serialisers import J_station_pompeSerializers
from station_app.modules.station_shift.serialisers import I_station_shiftSerializers

class J_station_affectationSerializers(FlexFieldsModelSerializer):
    shift_id = serializers.PrimaryKeyRelatedField(read_only=True)
    pompe_id = serializers.PrimaryKeyRelatedField(read_only=True)
    pompiste_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model = station_affectation
        fields = "__all__"
        expandable_fields = {
            'shift_id': I_station_shiftSerializers,
            'pompe_id': J_station_pompeSerializers,
            'pompiste_id': CustomTokenObtainPairSerializer,
        }

class I_station_affectationSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = station_affectation
        fields = "__all__"