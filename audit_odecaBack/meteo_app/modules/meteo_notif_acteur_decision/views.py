"""
Author: Franssen <franssen@mediabox.bi>
description: Views for MeteoNotifActeurDecision
Date: 2026-02-17
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from .models import MeteoNotifActeurDecision
from .serializers import (
    MeteoNotifActeurDecisionSerializer,
    InsertMeteoNotifActeurDecisionSerializer
)


class MeteoNotifActeurDecisionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoNotifActeurDecision.objects.all().order_by("-id")
    serializer_class_read = MeteoNotifActeurDecisionSerializer
    serializer_class_write = InsertMeteoNotifActeurDecisionSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        "alert_id",
        "zone_id",
        "acteur_id",
        "canal_id",
        "langage_code",
        "is_pilier",
        "created_at",
    ]

    search_fields = [
        "langage_code",
        "comment",
        "acteur_id__nom",
        "acteur_id__email",
        "acteur_id__telephone",
        "zone_id__ZONE_NAME",
        "canal_id__canal_nom",
    ]

    ordering_fields = ["id", "created_at", "is_pilier"]
    ordering = ["-id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

    #  endpoint personnalisé pour filtrer par is_pilier
    @action(detail=False, methods=["get"], url_path="by-pilier")
    def by_pilier(self, request):

        is_pilier = request.query_params.get("is_pilier")
        alert_id = request.query_params.get("alert_id")

        if is_pilier is None:
            return Response(
                {"detail": "Paramètre 'is_pilier' est obligatoire. Ex: ?is_pilier=1"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            is_pilier = int(is_pilier)
        except ValueError:
            return Response({"detail": "is_pilier doit être un entier."}, status=400)

        if is_pilier not in (0, 1, 2):
            return Response({"detail": "is_pilier doit être 0, 1 ou 2."}, status=400)

        queryset = self.get_queryset().filter(is_pilier=is_pilier)

        # Filtrage optionnel par alert_id
        if alert_id:
            queryset = queryset.filter(alert_id=alert_id)

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
