from rest_framework import serializers
from .models import vision_objectif
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_pilier.serialisers import J_vision_pilierSerializers
from vison_app.modules.vision_glob_objectif.serialisers import J_vision_glob_objectifSerializers
from vison_app.modules.vision_glob_pilier.serialisers import J_vision_glob_pilierSerializers
from vison_app.modules.vision_institution.serialisers import vision_institutionSerializers


class J_vision_objectifSerializers(FlexFieldsModelSerializer):
    id_pilier = serializers.PrimaryKeyRelatedField(read_only=True)
    id_objectif = serializers.PrimaryKeyRelatedField(read_only=True)
    code = serializers.CharField(read_only=True)  # Code généré automatiquement
    
    class Meta:
        model=vision_objectif
        fields="__all__"
        expandable_fields = {
          'id_pilier': J_vision_pilierSerializers,
          'id_objectif': J_vision_glob_objectifSerializers,
          }

class I_vision_objectifSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_objectif
        fields="__all__"