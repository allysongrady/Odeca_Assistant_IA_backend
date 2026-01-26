# serializers.py
from rest_framework import serializers
from .models import StatutContactClient

class StatutContactClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = StatutContactClient
        fields = "__all__"