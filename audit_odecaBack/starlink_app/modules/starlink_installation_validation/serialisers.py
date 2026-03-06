from rest_framework import serializers
from .models import starlink_installation_validation

class starlink_installation_validationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_installation_validation
        fields = '__all__'

class Insertstarlink_installation_validationSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_installation_validation
        fields = "__all__"