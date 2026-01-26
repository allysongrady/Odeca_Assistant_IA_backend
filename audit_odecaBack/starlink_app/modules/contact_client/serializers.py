# serializers.py
from rest_framework import serializers
from .models import ContactClient

class ContactClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactClient
        fields = "__all__"