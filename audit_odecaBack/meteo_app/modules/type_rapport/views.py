"""
Author : franssen <franssen@mediabox.bi>
description : CRUD ViewSets - types de rapport
date : 2026-02-17
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response

from cafe_app.utils import CustomPagination, DynamicExpandMixin

from .models import MeteoReportType
from .serializers import MeteoReportTypeSerializer, InsertMeteoReportTypeSerializer


class MeteoReportTypeAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoReportType.objects.all()
    serializer_class_read = MeteoReportTypeSerializer
    serializer_class_write = InsertMeteoReportTypeSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ["code", "is_active"]
    search_fields = ["code", "label", "description"]
    ordering_fields = ["report_type_id", "code", "label", "created_at"]
    ordering = ["-report_type_id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

    @action(detail=False, methods=["get"], url_path="active")
    def active(self, request):
        qs = self.get_queryset().filter(is_active=True).order_by("label")
        return Response(MeteoReportTypeSerializer(qs, many=True).data)
