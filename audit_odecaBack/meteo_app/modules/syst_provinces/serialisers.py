from rest_framework import serializers
from .models import *

class syst_provinces_serializer(serializers.ModelSerializer):
    class Meta:
        model = syst_provinces
        fields = "__all__"
