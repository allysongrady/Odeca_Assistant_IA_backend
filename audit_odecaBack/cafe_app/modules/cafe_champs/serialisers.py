from rest_framework import serializers
from .models import cafe_champs

class cafe_champsSerializers(serializers.ModelSerializer):
    class Meta:
        model=cafe_champs
        fields="__all__"
 
class insertcafe_champsSerializers(serializers.ModelSerializer):
    class Meta:
        model=cafe_champs
        fields="__all__"
        