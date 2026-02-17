"""
Author: franssen <franssen@mediabox.bi>
description: Serializers - types de rapport
Date: 2026-02-17
"""

from rest_framework import serializers
from .models import MeteoReportType


class MeteoReportTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoReportType
        fields = "__all__"


class InsertMeteoReportTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = MeteoReportType
        fields = "__all__"
        read_only_fields = ["report_type_id", "created_at"]
