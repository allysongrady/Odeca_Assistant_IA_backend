from rest_framework import serializers
from .models import module

class moduleSerializers(serializers.ModelSerializer):
    class Meta:
        model=module
        fields="__all__"


      