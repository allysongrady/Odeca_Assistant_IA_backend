from rest_framework import serializers
from .models import vision_pilier
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_institution.serialisers import vision_institutionSerializers
from vison_app.modules.vision_glob_pilier.serialisers import J_vision_glob_pilierSerializers


class J_vision_pilierSerializers(FlexFieldsModelSerializer):
    id_institution = serializers.PrimaryKeyRelatedField(read_only=True)
    id_pilier = serializers.PrimaryKeyRelatedField(read_only=True)
    code = serializers.CharField(read_only=True)  # Code généré automatiquement
    expand_id_pilier = J_vision_glob_pilierSerializers(source='id_pilier', read_only=True)
    
    class Meta:
        model=vision_pilier
        fields="__all__"
        expandable_fields = {
          'id_institution': vision_institutionSerializers,
          'id_pilier': J_vision_glob_pilierSerializers,
          }

class I_vision_pilierSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_pilier
        fields="__all__"