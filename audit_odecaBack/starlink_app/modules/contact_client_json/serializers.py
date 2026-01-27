# serializers.py
from rest_framework import serializers

from rest_flex_fields.serializers import FlexFieldsModelSerializer
from .models import ContactClientJson

class ContactClientJsonSerializer(FlexFieldsModelSerializer):
    class Meta:
        model = ContactClientJson
        fields = "__all__"