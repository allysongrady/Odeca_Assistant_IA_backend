from rest_framework import serializers
from .models import vision_valuer_cible
from rest_flex_fields import FlexFieldsModelSerializer

from vison_app.modules.vision_indicateur_cible.serialisers import J_vision_indicateur_cibleSerializers
from vison_app.modules.vision_variable_cible.serialisers import J_vision_variable_cibleSerializers

class J_vision_valuer_cibleSerializers(FlexFieldsModelSerializer):
    id_indicateur_cible = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_valuer_cible
        fields="__all__"
        expandable_fields = {
          'id_indicateur_cible': J_vision_indicateur_cibleSerializers,
          'id_variable_cible': J_vision_variable_cibleSerializers,
          }

class I_vision_valuer_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_valuer_cible
        fields="__all__"