from rest_framework import serializers
from .models import StarlinkAutreFrais


class I_StarlinkAutreFraisSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkAutreFrais
        fields = '__all__'