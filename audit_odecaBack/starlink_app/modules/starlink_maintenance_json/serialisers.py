from rest_framework import serializers
from .models import starlink_maintenance_json


class starlink_maintenance_jsonSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_maintenance_json
        fields = '__all__'


class Insertstarlink_maintenance_jsonSerializer(serializers.ModelSerializer):
    class Meta:
        model = starlink_maintenance_json
        fields = "__all__"