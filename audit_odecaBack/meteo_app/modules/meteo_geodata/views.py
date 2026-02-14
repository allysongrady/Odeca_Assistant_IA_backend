"""
    Author: franssen <franssen@mediabox.bi>
    description: Views pour les données géographiques météo
    Date: 2026-02-13
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoGeoData
from .serializers import (
    MeteoGeoDataSerializer,
    InsertMeteoGeoDataSerializer,
    MeteoGeoDataSummarySerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoGeoDataAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoGeoData.objects.all().order_by('id_geodata')
    serializer_class_read = MeteoGeoDataSerializer
    serializer_class_write = InsertMeteoGeoDataSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'id_geodata',
        'description',
        'ref',
    ]

    permit_list_expands = []

    search_fields = [
        'description',
        'ref',
    ]

    ordering_fields = [
        'id_geodata',
        'description',
        'ref',
    ]

    ordering = ['id_geodata']

    @action(detail=False, methods=['get'])
    def by_ref(self, request):
        """Récupérer les données groupées par référence"""
        queryset = self.get_queryset()
        refs = queryset.values('ref').annotate(count=Count('id_geodata'))
        return Response({
            'status': 'success',
            'data': list(refs)
        })

    @action(detail=False, methods=['get'])
    def search_by_description(self, request):
        """Rechercher par description (insensible à la casse)"""
        query = request.query_params.get('q', '')
        if not query:
            return Response(
                {'status': 'error', 'message': 'Paramètre q requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        queryset = self.get_queryset().filter(description__icontains=query)
        serializer = MeteoGeoDataSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Vue résumée de toutes les données géographiques"""
        queryset = self.get_queryset()
        serializer = MeteoGeoDataSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })
