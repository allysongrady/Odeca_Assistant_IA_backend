"""
Author : franssen <franssen@mediabox.bi>
description : Viewsets for meteo infrastructure (categorie)
date : 2026-02-16
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoInfraCategorie
from .serializers import (MeteoInfraCategorieSerializer, InsertMeteoInfraCategorieSerializer)


class MeteoInfraCategorieAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoInfraCategorie.objects.all()
    serializer_class_read = MeteoInfraCategorieSerializer
    serializer_class_write = InsertMeteoInfraCategorieSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ["infra_categorie_id", "created_at"]
    search_fields = ["description", "code"]
    ordering_fields = ["infra_categorie_id", "created_at"]
    ordering = ["-infra_categorie_id"]

    def get_serializer_class(self):
        if self.action in ["create", "update", "partial_update"]:
            return self.serializer_class_write
        return self.serializer_class_read

