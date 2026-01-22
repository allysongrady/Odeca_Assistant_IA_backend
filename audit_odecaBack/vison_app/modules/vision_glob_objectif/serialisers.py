from rest_framework import serializers
from .models import vision_glob_objectif
from rest_flex_fields import FlexFieldsModelSerializer


class J_vision_glob_objectifSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_glob_objectif
        fields = "__all__"

class I_vision_glob_objectifSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_glob_objectif
        fields = "__all__"