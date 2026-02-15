"""
Author: franssen <franssen@mediabox.bi>
description: Status action
Date: 2026-02-15
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count

from cafe_app.utils import CustomPagination, DynamicExpandMixin
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import MeteoStatusAction
from .serializers import (
    MeteoStatusActionSerializer,
    InsertMeteoStatusActionSerializer,
    MeteoStatusActionSummarySerializer,
)

class MeteoStatusActionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoStatusAction.objects.all().order_by('id')
    serializer_class_read = MeteoStatusActionSerializer
    serializer_class_write = InsertMeteoStatusActionSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ['id', 'label', 'created_at']
    permit_list_expands = []

    search_fields = ['label']
    ordering_fields = ['id', 'label', 'created_at']
    ordering = ['id']

    @action(detail=False, methods=['get'])
    def summary(self, request):
        queryset = self.get_queryset()
        serializer = MeteoStatusActionSummarySerializer(queryset, many=True)
        return Response({'status': 'success', 'count': len(serializer.data), 'data': serializer.data})

    @action(detail=False, methods=['get'])
    def stats(self, request):
        qs = self.get_queryset().values('label').annotate(count=Count('id')).order_by('-count')
        return Response({'status': 'success', 'data': list(qs)})

    @action(detail=False, methods=['get'])
    def search_by_label(self, request):
        q = request.query_params.get('q', '')
        if not q:
            return Response({'status': 'error', 'message': 'Paramètre q requis'}, status=status.HTTP_400_BAD_REQUEST)
        queryset = self.get_queryset().filter(label__icontains=q)
        serializer = MeteoStatusActionSummarySerializer(queryset, many=True)
        return Response({'status': 'success', 'count': len(serializer.data), 'data': serializer.data})

