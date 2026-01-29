from rest_framework import serializers
from .models import StarlinkEcheance

class I_StarlinkEcheanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkEcheance
        fields = '__all__'