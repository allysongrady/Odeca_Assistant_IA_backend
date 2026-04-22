from rest_framework import serializers
from .models import *

class provincesSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_provinces
        fields="__all__"

class provinces_oldSerializers(serializers.ModelSerializer):
    class Meta:
        model=syst_provinces_old
        fields="__all__"