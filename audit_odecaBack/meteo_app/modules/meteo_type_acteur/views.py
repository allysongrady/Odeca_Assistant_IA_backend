"""
Author: franssen <franssen@mediabox.bi>
description: Models for MeteoTypeActeur
Date: 2026-02-16
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoTypeActeur
from .serializers import MeteoTypeActeurSerializer, InsertMeteoTypeActeurSerializer


class MeteoTypeActeurAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoTypeActeur.objects.all()
    serializer_class_read = MeteoTypeActeurSerializer
    serializer_class_write = InsertMeteoTypeActeurSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination
    search_fields = ["label", "description"]
    ordering_fields = ["type_acteur_id", "created_at"]
    ordering = ["-type_acteur_id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read
