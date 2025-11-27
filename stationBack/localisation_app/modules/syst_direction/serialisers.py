from rest_framework import serializers
from .models import SystDirection

class I_SystDirectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = SystDirection
        fields = '__all__'
