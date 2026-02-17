"""
Author: Generated
description: Views for remonte_pilier
Date: 2026-02-17
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Sum, Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from cafe_app.utils import CustomPagination
from .models import RemontePilier
from .serializers import (
    RemontePilierSerializer,
    InsertRemontePilierSerializer,
    RemontePilierSummarySerializer
)
from .filters import RemontePilierFilter


class RemontePilierAPIView(viewsets.ModelViewSet):
    """
    API ViewSet pour les remontées pilier
    
    Endpoints:
    - GET /meteo/remonte-pilier/ - Liste toutes les remontées
    - POST /meteo/remonte-pilier/ - Créer une remontée
    - GET /meteo/remonte-pilier/{id}/ - Détails d'une remontée
    - PUT /meteo/remonte-pilier/{id}/ - Modifier une remontée
    - DELETE /meteo/remonte-pilier/{id}/ - Supprimer une remontée
    - GET /meteo/remonte-pilier/statistics/ - Statistiques
    - GET /meteo/remonte-pilier/by_alert/ - Remontées par alerte
    - GET /meteo/remonte-pilier/by_acteur/ - Remontées par acteur
    """
    
    queryset = RemontePilier.objects.all().order_by('-created_at')
    serializer_class = RemontePilierSerializer
    filterset_class = RemontePilierFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination
    
    search_fields = ['commentaire', 'path']
    ordering_fields = ['id', 'created_at', 'nombre', 'code_alerte']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Sélectionner le serializer approprié selon l'action"""
        if self.action in ['create', 'update', 'partial_update']:
            return InsertRemontePilierSerializer
        elif self.action in ['list']:
            return RemontePilierSerializer
        return RemontePilierSerializer
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Statistiques globales sur les remontées"""
        queryset = self.filter_queryset(self.get_queryset())
        
        stats = queryset.aggregate(
            total_remontees=Count('id'),
            total_nombre=Sum('nombre'),
            unique_alertes=Count('code_alerte', distinct=True),
            unique_acteurs=Count('id_acteur', distinct=True),
            unique_types=Count('id_type', distinct=True)
        )
        
        # Remontées par type
        by_type = queryset.values('id_type').annotate(
            count=Count('id'),
            total_nombre=Sum('nombre')
        ).order_by('-count')
        
        # Remontées par alerte
        by_alert = queryset.values('code_alerte').annotate(
            count=Count('id'),
            total_nombre=Sum('nombre')
        ).order_by('-count')[:10]
        
        return Response({
            'global_statistics': stats,
            'by_type': list(by_type),
            'top_alerts': list(by_alert)
        })
    
    @action(detail=False, methods=['get'])
    def by_alert(self, request):
        """Remontées groupées par alerte"""
        code_alerte = request.query_params.get('code_alerte')
        
        queryset = self.filter_queryset(self.get_queryset())
        
        if code_alerte:
            queryset = queryset.filter(code_alerte=code_alerte)
        
        alert_stats = queryset.values('code_alerte').annotate(
            remontee_count=Count('id'),
            total_nombre=Sum('nombre'),
            unique_acteurs=Count('id_acteur', distinct=True)
        ).order_by('-remontee_count')
        
        return Response({
            'alerts': list(alert_stats),
            'total_alerts': alert_stats.count()
        })
    
    @action(detail=False, methods=['get'])
    def by_acteur(self, request):
        """Remontées groupées par acteur"""
        id_acteur = request.query_params.get('id_acteur')
        
        queryset = self.filter_queryset(self.get_queryset())
        
        if id_acteur:
            queryset = queryset.filter(id_acteur=id_acteur)
        
        acteur_stats = queryset.values('id_acteur').annotate(
            remontee_count=Count('id'),
            total_nombre=Sum('nombre'),
            unique_alertes=Count('code_alerte', distinct=True)
        ).order_by('-remontee_count')
        
        return Response({
            'acteurs': list(acteur_stats),
            'total_acteurs': acteur_stats.count()
        })
    
    @action(detail=False, methods=['get'])
    def by_type(self, request):
        """Remontées groupées par type"""
        id_type = request.query_params.get('id_type')
        
        queryset = self.filter_queryset(self.get_queryset())
        
        if id_type:
            queryset = queryset.filter(id_type=id_type)
        
        type_stats = queryset.values('id_type').annotate(
            remontee_count=Count('id'),
            total_nombre=Sum('nombre')
        ).order_by('-remontee_count')
        
        return Response({
            'types': list(type_stats),
            'total_types': type_stats.count()
        })
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Remontées récentes"""
        limit = int(request.query_params.get('limit', 20))
        
        recent_remontees = self.get_queryset()[:limit]
        serializer = RemontePilierSummarySerializer(recent_remontees, many=True)
        
        return Response({
            'count': recent_remontees.count(),
            'remontees': serializer.data
        })
