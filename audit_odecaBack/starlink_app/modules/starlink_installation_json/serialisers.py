from rest_framework import serializers
from .models import starlink_installation_json

class starlink_installation_jsonSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_installation_json
        fields = '__all__'

class Insertstarlink_installation_jsonSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_installation_json
        fields = "__all__"