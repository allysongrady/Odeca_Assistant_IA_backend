from rest_framework import serializers
from .models import StarlinkExtensionMateriels


class I_StarlinkExtensionMaterielsSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkExtensionMateriels
        fields = '__all__'