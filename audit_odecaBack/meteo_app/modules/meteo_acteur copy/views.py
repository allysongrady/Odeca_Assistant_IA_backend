"""
Author: franssen <franssen@mediabox.bi>
description: Models for acteurs EWS
Date: 2026-02-16
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count

from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoActeur
from .serializers import MeteoActeurSerializer, InsertMeteoActeurSerializer


class MeteoActeurAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoActeur.objects.all().select_related(
        "type_acteur_id",
        "province_id",
        "commune_id",
        "zone_id",
        "colline_id"
    )
    serializer_class_read = MeteoActeurSerializer
    serializer_class_write = InsertMeteoActeurSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        "type_acteur_id",
        "province_id",
        "commune_id",
        "zone_id",
        "colline_id",
        "is_active",
    ]

    search_fields = ["nom", "email", "organisation"]
    ordering_fields = ["acteur_id", "nom", "created_at"]
    ordering = ["-acteur_id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

    @action(detail=False, methods=["get"], url_path="stats-by-type")
    def stats_by_type(self, request):
        qs = self.get_queryset()
        data = qs.values("type_acteur_id__label").annotate(
            total=Count("acteur_id")
        ).order_by("-total")
        return Response(list(data))