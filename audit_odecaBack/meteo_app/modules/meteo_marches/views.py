"""
    Author: franssen <franssen@mediabox.bi>
    description: Views pour les marchés
    Date: 2026-02-13
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoMarches
from .serializers import (
    MeteoMarchesSerializer,
    InsertMeteoMarchesSerializer,
    MeteoMarchesSummarySerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoMarchesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoMarches.objects.all().order_by('marche_id')
    serializer_class_read = MeteoMarchesSerializer
    serializer_class_write = InsertMeteoMarchesSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'marche_id',
        'description',
        'status',
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
    ]

    permit_list_expands = []

    search_fields = [
        'description',
    ]

    ordering_fields = [
        'marche_id',
        'description',
        'status',
        'date_fin_prix',
    ]

    ordering = ['marche_id']

    @action(detail=False, methods=['get'])
    def by_province(self, request):
        """Récupérer les marchés groupés par province"""
        queryset = self.get_queryset()
        provinces = queryset.values('province_id').annotate(count=Count('marche_id'))
        return Response({
            'status': 'success',
            'data': list(provinces)
        })

    @action(detail=False, methods=['get'])
    def active(self, request):
        """Récupérer les marchés actifs"""
        queryset = self.get_queryset().filter(status=True)
        serializer = MeteoMarchesSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Vue résumée de tous les marchés"""
        queryset = self.get_queryset()
        serializer = MeteoMarchesSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })
