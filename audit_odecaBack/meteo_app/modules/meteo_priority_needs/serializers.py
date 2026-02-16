from rest_framework import serializers
from .models import MeteoPriorityNeeds


class MeteoPriorityNeedsSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoPriorityNeeds
        fields = ["id", "description", "created_at"]
        read_only_fields = ["id", "created_at"]
