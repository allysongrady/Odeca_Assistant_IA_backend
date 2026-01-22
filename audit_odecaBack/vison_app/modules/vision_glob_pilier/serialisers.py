from rest_framework import serializers
from .models import vision_glob_pilier
from rest_flex_fields import FlexFieldsModelSerializer


class J_vision_glob_pilierSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_glob_pilier
        fields = "__all__"

class I_vision_glob_pilierSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_glob_pilier
        fields = "__all__"