"""
    Author: franssen <franssen@mediabox.bi>
    description: Views pour les hôpitaux et CDS
    Date: 2026-02-13
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoHopitalCds
from .serializers import (
    MeteoHopitalCdsSerializer,
    InsertMeteoHopitalCdsSerializer,
    MeteoHopitalCdsSummarySerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoHopitalCdsAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoHopitalCds.objects.all().order_by('id')
    serializer_class_read = MeteoHopitalCdsSerializer
    serializer_class_write = InsertMeteoHopitalCdsSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'id',
        'nom_fosa',
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
    ]

    permit_list_expands = []

    search_fields = [
        'nom_fosa',
    ]

    ordering_fields = [
        'id',
        'nom_fosa',
        'province_id',
        'commune_id',
    ]

    ordering = ['id']

    @action(detail=False, methods=['get'])
    def by_province(self, request):
        """Récupérer les hôpitaux groupés par province"""
        queryset = self.get_queryset()
        provinces = queryset.values('province_id').annotate(count=Count('id'))
        return Response({
            'status': 'success',
            'data': list(provinces)
        })

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Vue résumée de tous les hôpitaux"""
        queryset = self.get_queryset()
        serializer = MeteoHopitalCdsSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })
