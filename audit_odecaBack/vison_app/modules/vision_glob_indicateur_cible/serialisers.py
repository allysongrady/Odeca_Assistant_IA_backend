from rest_framework import serializers
from .models import vision_glob_indicateur_cible
from rest_flex_fields import FlexFieldsModelSerializer


class J_vision_glob_indicateur_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_glob_indicateur_cible
        fields = "__all__"

class I_vision_glob_indicateur_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model = vision_glob_indicateur_cible
        fields = "__all__"