"""
    Author: Franssen <franssen@mediabox.bi>
    Date: 2026-02-15
    Description: Serializer for meteo_priority_needs table
"""
from rest_framework import serializers
from .models import MeteoPriorityNeeds

class MeteoPriorityNeedsSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoPriorityNeeds
        fields = '__all__'


class InsertMeteoPriorityNeedsSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoPriorityNeeds
        fields = ['description']