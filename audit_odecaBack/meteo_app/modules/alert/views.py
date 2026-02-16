"""
    Author: franssen <franssen@mediabox.bi>
    description: API view for meteo_alert table
    Date: 2026-02-13
"""

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from cafe_app.utils import CustomPagination
from .models import MeteoAlert
from .serializers import InsertMeteoAlertSerializer, MeteoAlertSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoAlertAPIView(viewsets.ModelViewSet):
    queryset = MeteoAlert.objects.all().order_by('-id')
    serializer_class = MeteoAlertSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ['id', 'code', 'label', 'statut', 'meteo_indicator_measure_id']
    search_fields = ['code', 'label', 'description']
    ordering_fields = ['id', 'code', 'label', 'created_at', 'statut']
    ordering = ['-id']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return InsertMeteoAlertSerializer
        return MeteoAlertSerializer
    
    @action(detail=False, methods=['get'], url_path='by-status')
    def by_status(self, request):
        """
        Filtre les alertes par statut
        GET /meteo/alerts/by-status/?statut=0
        """
        statut = request.query_params.get('statut')
        if statut is None:
            return Response({'error': 'Le paramètre statut est requis'}, status=400)
        
        queryset = self.get_queryset().filter(statut=statut)
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='by-measure')
    def by_measure(self, request):
        """
        Récupère toutes les alertes pour une mesure donnée
        GET /meteo/alerts/by-measure/?measure_id=123
        """
        measure_id = request.query_params.get('measure_id')
        if not measure_id:
            return Response({'error': 'Le paramètre measure_id est requis'}, status=400)
        
        queryset = self.get_queryset().filter(meteo_indicator_measure_id=measure_id)
        serializer = self.get_serializer(queryset, many=True)
        
        return Response({
            'measure_id': measure_id,
            'count': queryset.count(),
            'alerts': serializer.data
        })
    
    @action(detail=True, methods=['post'], url_path='update-status')
    def update_status(self, request, pk=None):
        """
        Met à jour le statut d'une alerte
        POST /meteo/alerts/{id}/update-status/
        Body: {"statut": 1}
        """
        alert = self.get_object()
        new_status = request.data.get('statut')
        
        if new_status is None:
            return Response({'error': 'Le champ statut est requis'}, status=400)
        
        alert.statut = new_status
        alert.save()
        
        serializer = self.get_serializer(alert)
        return Response({
            'message': 'Statut mis à jour avec succès',
            'alert': serializer.data
        })