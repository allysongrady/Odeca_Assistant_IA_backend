# serializers.py
from rest_framework import serializers

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import InsattationKitStarlinkJson

class InsattationKitStarlinkJsonSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = InsattationKitStarlinkJson
        fields = "__all__"