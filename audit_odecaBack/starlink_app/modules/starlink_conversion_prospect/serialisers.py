from rest_framework import serializers

from .models import StarlinkConversionProspect


class StarlinkConversionProspectSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkConversionProspect
        fields = "__all__"
        read_only_fields = ("id", "date_conversion", "created_at")


class InsertStarlinkConversionProspectSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkConversionProspect
        fields = "__all__"
        read_only_fields = ("id", "date_conversion", "created_at")
