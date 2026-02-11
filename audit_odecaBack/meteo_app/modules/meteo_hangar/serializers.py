# serializers.py
from rest_framework import serializers

from localisation_app.modules.collines.serialisers import collinesSerializers
from localisation_app.modules.zones.serialisers import zonesSerializers
from localisation_app.modules.communes.serialisers import communesSerializers
from localisation_app.modules.provinces.serialisers import provincesSerializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import MeteoHangar

class MeteoHangarSerializer(FlexFieldsModelSerializer):
    TYPE_CLIENT = serializers.PrimaryKeyRelatedField(read_only=True)
    ID_STATUT_CONTACT = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=MeteoHangar
        fields="__all__"
        expandable_fields = {
          'province_id': provincesSerializers,
          'commune_id': communesSerializers,
          'zone_id': zonesSerializers,
          'colline_id': collinesSerializers,
          }

class insertMeteoHangarSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=MeteoHangar
        fields="__all__"