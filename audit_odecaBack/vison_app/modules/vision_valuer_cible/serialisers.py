from rest_framework import serializers
from .models import vision_valuer_cible
from rest_flex_fields import FlexFieldsModelSerializer

from vison_app.modules.vision_objectif_indicateur_effet.serialisers import J_vision_objectif_indicateur_effetSerializers


class J_vision_valuer_cibleSerializers(FlexFieldsModelSerializer):
    ID_INDICATIF_CIBLE = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_valuer_cible
        fields="__all__"
        expandable_fields = {
          'ID_INDICATIF_CIBLE': J_vision_objectif_indicateur_effetSerializers,
          }

class I_vision_valuer_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_valuer_cible
        fields="__all__"