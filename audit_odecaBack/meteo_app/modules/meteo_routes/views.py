"""
    Author: franssen <franssen@mediabox.bi>
    description: Views pour les routes
    Date: 2026-02-13
"""
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Sum
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoRoutes
from .serializers import (
    MeteoRoutesSerializer,
    InsertMeteoRoutesSerializer,
    MeteoRoutesSummarySerializer
)
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoRoutesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoRoutes.objects.all().order_by('id_route')
    serializer_class_read = MeteoRoutesSerializer
    serializer_class_write = InsertMeteoRoutesSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'id_route',
        'code_route',
        'type_route',
        'etat_route',
        'status',
        'province_id',
        'commune_id',
    ]

    permit_list_expands = []

    search_fields = [
        'nom_route',
        'code_route',
        'observations',
    ]

    ordering_fields = [
        'id_route',
        'nom_route',
        'type_route',
        'longueur_km',
        'etat_route',
        'date_construction',
    ]

    ordering = ['id_route']

    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Récupérer les routes groupées par type"""
        queryset = self.get_queryset()
        types = queryset.values('type_route').annotate(
            count=Count('id_route'),
            total_length=Sum('longueur_km')
        )
        return Response({
            'status': 'success',
            'data': list(types)
        })

    @action(detail=False, methods=['get'])
    def by_etat(self, request):
        """Récupérer les routes groupées par état"""
        queryset = self.get_queryset()
        etats = queryset.values('etat_route').annotate(count=Count('id_route'))
        return Response({
            'status': 'success',
            'data': list(etats)
        })

    @action(detail=False, methods=['get'])
    def summary(self, request):
        """Vue résumée de toutes les routes"""
        queryset = self.get_queryset()
        serializer = MeteoRoutesSummarySerializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': len(serializer.data),
            'data': serializer.data
        })
