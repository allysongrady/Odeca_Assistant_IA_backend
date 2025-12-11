from rest_framework import serializers
from .models import commercial_boutique
from rest_flex_fields import FlexFieldsModelSerializer
from station_app.modules.commercial_type_boutique.serialisers import I_commercial_type_boutiqueSerializers


class J_commercial_boutiqueSerializers(FlexFieldsModelSerializer):
    type_boutique_id = serializers.PrimaryKeyRelatedField(read_only=True)
   
    class Meta:
        model=commercial_boutique
        fields="__all__"
        expandable_fields = {
          'type_boutique_id': I_commercial_type_boutiqueSerializers,
   
          }

class I_commercial_boutiqueSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=commercial_boutique
        fields="__all__"