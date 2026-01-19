from rest_framework import serializers
from .models import vision_pilier
from rest_flex_fields import FlexFieldsModelSerializer
from vison_app.modules.vision_institution.serialisers import vision_institutionSerializers


class J_vision_pilierSerializers(FlexFieldsModelSerializer):
    ID_INSTITUTION = serializers.PrimaryKeyRelatedField(read_only=True)
    class Meta:
        model=vision_pilier
        fields="__all__"
        expandable_fields = {
          'ID_INSTITUTION': vision_institutionSerializers,
          }

class I_vision_pilierSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_pilier
        fields="__all__"