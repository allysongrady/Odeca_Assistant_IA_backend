from rest_framework import serializers
from .models import vision_glob_indicateur_effet
from rest_flex_fields import FlexFieldsModelSerializer


class J_vision_glob_indicateur_effetSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_glob_indicateur_effet
        fields = "__all__"

class I_vision_glob_indicateur_effetSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_glob_indicateur_effet
        fields = "__all__"