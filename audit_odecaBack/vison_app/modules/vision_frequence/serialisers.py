from rest_framework import serializers
from .models import vision_frequence

class vision_frequenceSerializers(serializers.ModelSerializer):
    class Meta:
        model=vision_frequence
        fields="__all__"
