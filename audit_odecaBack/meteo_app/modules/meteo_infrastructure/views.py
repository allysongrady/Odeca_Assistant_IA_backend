"""
Author : franssen <franssen@mediabox.bi>
description : Viewsets for meteo infrastructure (infrastructure)
date : 2026-02-16
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count

from cafe_app.utils import CustomPagination, DynamicExpandMixin

from .models import MeteoInfrastructure
from .serializers import (MeteoInfrastructureSerializer, InsertMeteoInfrastructureSerializer,)


class MeteoInfrastructureAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoInfrastructure.objects.all().select_related(
        "infrastructure_type_id",
        "province_id",
        "commune_id",
        "zone_id",
        "colline_id",
    )
    serializer_class_read = MeteoInfrastructureSerializer
    serializer_class_write = InsertMeteoInfrastructureSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'infrastructure_type_id',
        'infrastructure_type_id__infra_categorie_id',
        'province_id',
        'commune_id',
        'commune_id__PROVINCE_ID',
        'zone_id',
        'zone_id__COMMUNE_ID',
        'zone_id__COMMUNE_ID__PROVINCE_ID',
        'colline_id',
        'colline_id__ZONE_ID',
        'colline_id__ZONE_ID__COMMUNE_ID',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
    ]

    permit_list_expands = [
        'infrastructure_type_id',
        'infrastructure_type_id.infra_categorie_id',
        'province_id',
        'commune_id',
        'commune_id.PROVINCE_ID',
        'zone_id',
        'zone_id.COMMUNE_ID',
        'zone_id.COMMUNE_ID.PROVINCE_ID',
        'colline_id',
        'colline_id.ZONE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
    ]

    search_fields = [
        'code',
        'nom',
        'infrastructure_type_id__label',
        'province_id__PROVINCE_NAME',
        'province_id__OBJECTIF',
        'province_id__PROVINCE_LONGITUDE',
        'commune_id__COMMUNE_NAME',
        'commune_id__PROVINCE_ID__PROVINCE_NAME',
        'commune_id__PROVINCE_ID__OBJECTIF',
        'commune_id__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone_id__ZONE_NAME',
        'zone_id__COMMUNE_ID__COMMUNE_NAME',
        'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'zone_id__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone_id__LATITUDE',
        'zone_id__LONGITUDE',
        'colline_id__COLLINE_NAME',
        'colline_id__ZONE_ID__ZONE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__COMMUNE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'colline_id__ZONE_ID__LATITUDE',
        'colline_id__ZONE_ID__LONGITUDE',
        'colline_id__LATITUDE',
        'colline_id__LONGITUDE',
        'niveau_risque',
        'operateur',
    ]

    ordering_fields = [
        "infrastructure_id",
        "nom",
        "criticite",
        "created_at",
        "updated_at",
        "date_mise_en_service",
    ]

    ordering = ["-infrastructure_id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

    @action(detail=False, methods=["get"], url_path="stats-by-type")
    def stats_by_type(self, request):
        """
        Stats: nombre d'infrastructures par type
        GET /api/infrastructures/stats-by-type/?statut=true
        """
        qs = self.filter_queryset(self.get_queryset())
        data = qs.values("infrastructure_type_id__label").annotate(total=Count("infrastructure_id")).order_by("-total")
        return Response(list(data))