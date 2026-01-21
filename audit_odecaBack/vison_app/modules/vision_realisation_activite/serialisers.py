from rest_framework import serializers
from .models import vision_realisation_activite
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_realisation.serialisers import J_vision_realisationSerializers

class J_vision_realisation_activiteSerializers(FlexFieldsModelSerializer):
    realisation_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_realisation_activite
        fields="__all__"
        expandable_fields = {
          'realisation_id': J_vision_realisationSerializers,
          }

class I_vision_realisation_activiteSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_realisation_activite
        fields="__all__"