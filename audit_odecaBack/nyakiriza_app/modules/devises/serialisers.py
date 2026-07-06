from rest_framework import serializers
from rest_flex_fields.serializers import FlexFieldsModelSerializer

from .models import devises


class DeviseSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = devises
        fields = "__all__"
