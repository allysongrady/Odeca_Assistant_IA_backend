"""
    Author: franssen <franssen@mediabox.bi>
    description: API view for meteo_alert table
    Date: 2026-02-13
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoAlert, MeteoAlert
from .serializers import InsertMeteoAlertSerializer, MeteoAlertSerializer, MeteoAlertSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework.filters import SearchFilter, OrderingFilter

class MeteoAlertAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoAlert.objects.all().order_by('id')
    serializer_class_read = MeteoAlertSerializer
    serializer_class_write = InsertMeteoAlertSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ['id', 'code', 'label']
    search_fields = ['code', 'label', 'description']
    ordering_fields = ['id', 'code', 'label']
    ordering = ['id']