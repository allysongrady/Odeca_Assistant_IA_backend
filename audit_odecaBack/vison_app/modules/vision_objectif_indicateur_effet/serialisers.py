from rest_framework import serializers
from .models import vision_objectif_indicateur_effet
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_objectif.serialisers import J_vision_objectifSerializers
from vison_app.modules.vision_glob_indicateur_effet.serialisers import J_vision_glob_indicateur_effetSerializers


class J_vision_objectif_indicateur_effetSerializers(FlexFieldsModelSerializer):
    id_objectif = serializers.PrimaryKeyRelatedField(read_only=True)
    id_indicateur_effet = serializers.PrimaryKeyRelatedField(read_only=True)
    code = serializers.CharField(read_only=True)  # Code généré automatiquement
    
    class Meta:
        model=vision_objectif_indicateur_effet
        fields="__all__"
        expandable_fields = {
          'id_objectif': J_vision_objectifSerializers,
          'id_indicateur_effet': J_vision_glob_indicateur_effetSerializers,
          }

class I_vision_objectif_indicateur_effetSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_objectif_indicateur_effet
        fields="__all__"