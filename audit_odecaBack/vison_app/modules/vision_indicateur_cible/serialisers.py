from rest_framework import serializers
from .models import vision_indicateur_cible
from rest_flex_fields import FlexFieldsModelSerializer

from vison_app.modules.vision_objectif_indicateur_effet.serialisers import J_vision_objectif_indicateur_effetSerializers

class J_vision_indicateur_cibleSerializers(FlexFieldsModelSerializer):
    id_indicateur_effet = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_indicateur_cible
        fields="__all__"
        expandable_fields = {
          'id_indicateur_effet': J_vision_objectif_indicateur_effetSerializers,
          }

class I_vision_indicateur_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_indicateur_cible
        fields="__all__"