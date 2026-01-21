from rest_framework import serializers
from .models import vision_realisation_preuve
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_realisation.serialisers import J_vision_realisationSerializers

class J_vision_realisation_preuveSerializers(FlexFieldsModelSerializer):
    realisation_id = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_realisation_preuve
        fields="__all__"
        expandable_fields = {
          'realisation_id': J_vision_realisationSerializers,
          }

class I_vision_realisation_preuveSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_realisation_preuve
        fields="__all__"