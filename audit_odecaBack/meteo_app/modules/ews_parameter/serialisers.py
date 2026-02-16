from rest_framework import serializers
from .models import *


class ews_parameter_serializer(serializers.ModelSerializer):
    class Meta:
        model = ews_parameter
        fields = "__all__"
