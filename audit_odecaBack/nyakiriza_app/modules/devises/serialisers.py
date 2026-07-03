from rest_framework import serializers

from .models import devises


class DeviseSerializer(serializers.ModelSerializer):
    class Meta:
        model = devises
        fields = "__all__"