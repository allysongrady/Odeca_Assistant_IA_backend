from rest_framework import serializers
from .models import countries

class countriesSerializers(serializers.ModelSerializer):

    class Meta:
        model=countries
        fields="__all__"

 
       