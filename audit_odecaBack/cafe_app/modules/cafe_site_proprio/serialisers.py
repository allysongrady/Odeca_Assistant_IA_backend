from rest_framework import serializers
from .models import *

class cafe_site_proprioSerializers(serializers.ModelSerializer):
    class Meta:
        model=cafe_site_proprio
        fields="__all__"
 
       
class cafe_site_proprio2Serializers(serializers.ModelSerializer):
    class Meta:
        model=cafe_site_proprio2
        fields="__all__"
 
       