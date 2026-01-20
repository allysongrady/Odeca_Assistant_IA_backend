from rest_framework import serializers
from .models import vision_institution

# class I_vision_institutionSerializers(serializers.ModelSerializer):
#     class Meta:
#         model=vision_institution
#         fields="__all__"

class vision_institutionSerializers(serializers.ModelSerializer):
    class Meta:
        model=vision_institution
        fields="__all__"
 
