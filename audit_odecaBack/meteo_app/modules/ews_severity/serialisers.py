from rest_framework import serializers
from .models import *

class ews_severity_serializer(serializers.ModelSerializer):
    class Meta:
        model = ews_severity
        fields = "__all__"

