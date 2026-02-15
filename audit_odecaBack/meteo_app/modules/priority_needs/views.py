"""
    Author: franssen <franssen@mediabox.bi>
    description: API View for meteo_priority_needs table
    Date: 2026-02-13
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoPriorityNeeds, MeteoPriorityNeeds
from .serializers import InsertMeteoPriorityNeedsSerializer, InsertMeteoPriorityNeedsSerializer, InsertMeteoWeatherStationSerializer, MeteoPriorityNeedsSerializer, MeteoPriorityNeedsSerializer, MeteoWeatherStationMeteoSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoPriorityNeedsAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoPriorityNeeds.objects.all().order_by('id')
    serializer_class_read = MeteoPriorityNeedsSerializer
    serializer_class_write = InsertMeteoPriorityNeedsSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ['id', 'description']
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']