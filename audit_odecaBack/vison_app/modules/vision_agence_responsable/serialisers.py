from rest_framework import serializers
from .models import vision_agence_responsable

class vision_agence_responsableSerializers(serializers.ModelSerializer):
    class Meta:
        model=vision_agence_responsable
        fields="__all__"
