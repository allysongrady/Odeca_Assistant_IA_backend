"""
Author: franssen <franssen@mediabox.bi>
description: Serializers - besoins prioritaires
Date: 2026-02-17
"""
from rest_framework import serializers
from .models import MeteoPriorityNeeds

class MeteoPriorityNeedSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoPriorityNeeds
        fields = "__all__"


class InsertMeteoPriorityNeedSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoPriorityNeeds
        fields = "__all__"
        read_only_fields = ["need_id", "created_at"]