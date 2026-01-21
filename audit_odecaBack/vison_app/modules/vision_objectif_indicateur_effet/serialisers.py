from rest_framework import serializers
from .models import vision_objectif_indicateur_effet
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_objectif.serialisers import J_vision_objectifSerializers


class J_vision_objectif_indicateur_effetSerializers(FlexFieldsModelSerializer):
    id_objectif = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_objectif_indicateur_effet
        fields="__all__"
        expandable_fields = {
          'id_objectif': J_vision_objectifSerializers,
          }

class I_vision_objectif_indicateur_effetSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_objectif_indicateur_effet
        fields="__all__"