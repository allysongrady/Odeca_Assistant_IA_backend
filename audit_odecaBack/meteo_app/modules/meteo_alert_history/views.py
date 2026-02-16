"""
    Author: Generated
    description: ViewSet pour l'historique des alertes météo
    Date: 2026-02-16
"""
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count
from django.utils import timezone
from datetime import timedelta
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from cafe_app.utils import CustomPagination
from .models import MeteoAlertHistory
from .serialisers import (
    MeteoAlertHistorySerializer,
    InsertMeteoAlertHistorySerializer,
    MeteoAlertHistorySummarySerializer
)


class MeteoAlertHistoryAPIView(viewsets.ModelViewSet):
    queryset = MeteoAlertHistory.objects.all().order_by('-created_at')
    serializer_class = MeteoAlertHistorySerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'id',
        'indicator_measure_id',
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
        'admin_id',
        'alert_id',
        'meteo_status_action_id',
        'indicator_type_source_id',
        'level',
        'effective_from',
        'effective_to',
        'created_at',
    ]

    search_fields = [
        'level',
        'comment',
    ]

    ordering_fields = ['id', 'created_at', 'effective_from', 'effective_to', 'level']
    ordering = ['-created_at']

    def get_serializer_class(self):
        """Sélectionner le serializer approprié selon l'action"""
        if self.action in ['create', 'update', 'partial_update']:
            return InsertMeteoAlertHistorySerializer
        return MeteoAlertHistorySerializer

    @action(detail=False, methods=['get'])
    def by_level(self, request):
        """Statistiques par niveau d'alerte"""
        stats_qs = self.get_queryset().values('level').annotate(
            count=Count('id')
        ).order_by('-count')
        return Response({
            'status': 'success',
            'data': list(stats_qs)
        })

    @action(detail=True, methods=['post'])
    def close_alert(self, request, pk=None):
        """Fermer une alerte (définir effective_to)"""
        obj = self.get_object()
        
        if obj.effective_to is not None:
            return Response(
                {'status': 'error', 'message': 'Cette alerte est déjà fermée.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        obj.effective_to = timezone.now()
        obj.save(update_fields=['effective_to'])

        return Response({
            'status': 'success',
            'id': obj.id,
            'effective_to': obj.effective_to,
            'message': 'Alerte fermée avec succès'
        })
