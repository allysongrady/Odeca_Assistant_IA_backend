from rest_framework import serializers
from .models import syst_provinces

class provincesSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_provinces
        fields="__all__"