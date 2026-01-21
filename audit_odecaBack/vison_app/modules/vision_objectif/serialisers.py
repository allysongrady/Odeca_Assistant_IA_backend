from rest_framework import serializers
from .models import vision_objectif
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_pilier.serialisers import J_vision_pilierSerializers


class J_vision_objectifSerializers(FlexFieldsModelSerializer):
    id_pilier = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_objectif
        fields="__all__"
        expandable_fields = {
          'id_pilier': J_vision_pilierSerializers,
          }

class I_vision_objectifSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_objectif
        fields="__all__"