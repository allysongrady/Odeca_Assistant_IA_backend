from rest_framework import serializers
from .models import TypeClient

class TypeClientSerializer(serializers.ModelSerializer):
    class Meta:
        model=TypeClient
        fields="__all__"
 
       