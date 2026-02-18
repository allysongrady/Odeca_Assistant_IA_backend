"""
    Author: franssen <franssen@mediabox.bi>
    description: Indicateur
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
from .models import MeteoIndicator


from .serializers import (
    MeteoIndicatorSerializer,
    InsertMeteoIndicatorSerializer,
    MeteoIndicatorSummarySerializer,
)

class MeteoIndicatorAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoIndicator.objects.all().order_by('numerotation', 'id')
    serializer_class_read = MeteoIndicatorSerializer
    serializer_class_write = InsertMeteoIndicatorSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ['id', 'code', 'label', 'unit', 'created_at', 'numerotation']
    permit_list_expands = []

    search_fields = ['code', 'label', 'unit']
    ordering_fields = ['id', 'code', 'label', 'unit', 'created_at', 'numerotation']
    ordering = ['numerotation', 'id']

    @action(detail=False, methods=['get'])
    def summary(self, request):
        queryset = self.get_queryset()
        serializer = MeteoIndicatorSummarySerializer(queryset, many=True)
        return Response({'status': 'success', 'count': len(serializer.data), 'data': serializer.data})

    @action(detail=False, methods=['get'])
    def by_unit(self, request):
        """Groupé par unité"""
        qs = self.get_queryset().values('unit').annotate(count=Count('id')).order_by('-count')
        return Response({'status': 'success', 'data': list(qs)})

    @action(detail=False, methods=['get'])
    def search_by_code(self, request):
        q = request.query_params.get('q', '')
        if not q:
            return Response({'status': 'error', 'message': 'Paramètre q requis'}, status=status.HTTP_400_BAD_REQUEST)
        queryset = self.get_queryset().filter(code__icontains=q)
        serializer = MeteoIndicatorSummarySerializer(queryset, many=True)
        return Response({'status': 'success', 'count': len(serializer.data), 'data': serializer.data})