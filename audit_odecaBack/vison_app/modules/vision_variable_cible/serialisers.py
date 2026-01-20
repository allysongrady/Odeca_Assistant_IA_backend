from rest_framework import serializers
from .models import vision_variable_cible
from rest_flex_fields import FlexFieldsModelSerializer

class J_vision_variable_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_variable_cible
        fields="__all__"

class I_vision_variable_cibleSerializers(FlexFieldsModelSerializer):
    class Meta:
        model=vision_variable_cible
        fields="__all__"
