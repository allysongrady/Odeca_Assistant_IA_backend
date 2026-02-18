"""
Author : franssen <franssen@mediabox.bi>
description : Viewsets for meteo infrastructure (type)
date : 2026-02-16
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoInfrastructureType
from .serializers import (MeteoInfrastructureTypeSerializer, InsertMeteoInfrastructureTypeSerializer,)


class MeteoInfrastructureTypeAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoInfrastructureType.objects.all().select_related("infra_categorie_id")
    serializer_class_read = MeteoInfrastructureTypeSerializer
    serializer_class_write = InsertMeteoInfrastructureTypeSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ["infrastructure_type_id", "infra_categorie_id", "created_at"]
    search_fields = ["label", "infra_categorie_id__description"]
    ordering_fields = ["infrastructure_type_id", "label", "created_at"]
    ordering = ["-infrastructure_type_id"]
    permit_list_expands = ["infra_categorie_id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

    @action(detail=False, methods=["get"], url_path="by-categorie")
    def by_categorie(self, request):
        """
        GET /api/infrastructure-types/by-categorie/?infra_categorie_id=1
        """
        cid = request.query_params.get("infra_categorie_id")
        if not cid:
            return Response({"detail": "infra_categorie_id est requis."}, status=400)

        qs = self.get_queryset().filter(infra_categorie_id_id=cid).order_by("label")
        page = self.paginate_queryset(qs)
        if page is not None:
            ser = self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)

        ser = self.get_serializer(qs, many=True)
        return Response({"infra_categorie_id": int(cid), "count": qs.count(), "results": ser.data})
