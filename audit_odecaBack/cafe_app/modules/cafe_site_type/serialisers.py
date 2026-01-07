from rest_framework import serializers
from .models import cafe_site_type

class cafe_site_typeSerializers(serializers.ModelSerializer):
    class Meta:
        model=cafe_site_type
        fields="__all__"
 
       