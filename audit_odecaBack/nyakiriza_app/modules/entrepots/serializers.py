from rest_framework import serializers

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.provinces.serialisers import provincesSerializers

from .models import entrepots


class EntrepotSerializer(FlexFieldsModelSerializer):
    province_id = serializers.PrimaryKeyRelatedField(read_only=True)
    commune_id = serializers.PrimaryKeyRelatedField(read_only=True)
    zone_id = serializers.PrimaryKeyRelatedField(read_only=True)
    colline_id = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = entrepots
        fields = "__all__"
        expandable_fields = {
            'province_id': provincesSerializers,
            'commune_id': communesSerializers,
            'zone_id': zonesSerializers,
            'colline_id': collinesSerializers
        }
