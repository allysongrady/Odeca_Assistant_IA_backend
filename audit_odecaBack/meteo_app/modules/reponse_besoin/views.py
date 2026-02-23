"""
Author: Generated
description: Views for reponse_besoin
Date: 2026-02-17
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from cafe_app.utils import CustomPagination
from .models import ReponseBesoin
from .serializers import (
    ReponseBesoinSerializer,
    InsertReponseBesoinSerializer,
    ReponseBesoinSummarySerializer
)
from .filters import ReponseBesoinFilter


class ReponseBesoinAPIView(viewsets.ModelViewSet):

    
    queryset = ReponseBesoin.objects.all().order_by('-created_at')
    serializer_class = ReponseBesoinSerializer
    filterset_class = ReponseBesoinFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination
    
    ordering_fields = ['id', 'created_at', 'id_remonte', 'id_besoin']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Sélectionner le serializer approprié selon l'action"""
        if self.action in ['create', 'update', 'partial_update']:
            return InsertReponseBesoinSerializer
        return ReponseBesoinSerializer
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Statistiques globales sur les réponses aux besoins"""
        queryset = self.filter_queryset(self.get_queryset())
        
        stats = queryset.aggregate(
            total_reponses=Count('id'),
            unique_remontes=Count('id_remonte', distinct=True),
            unique_besoins=Count('id_besoin', distinct=True)
        )
        
        # Réponses par besoin
        by_besoin = queryset.values('id_besoin').annotate(
            count=Count('id')
        ).order_by('-count')
        
        # Réponses par remontée
        by_remonte = queryset.values('id_remonte').annotate(
            count=Count('id')
        ).order_by('-count')[:10]
        
        return Response({
            'global_statistics': stats,
            'by_besoin': list(by_besoin),
            'top_remontes': list(by_remonte)
        })
    
    @action(detail=False, methods=['get'])
    def by_remonte(self, request):
        """Réponses groupées par remontée"""
        id_remonte = request.query_params.get('id_remonte')
        
        queryset = self.filter_queryset(self.get_queryset())
        
        if id_remonte:
            queryset = queryset.filter(id_remonte=id_remonte)
            serializer = ReponseBesoinSerializer(
                queryset, 
                many=True,
                context={'request': request}
            )
            return Response({
                'id_remonte': id_remonte,
                'count': queryset.count(),
                'reponses': serializer.data
            })
        
        # Grouper par remontée
        remonte_stats = queryset.values('id_remonte').annotate(
            reponse_count=Count('id'),
            unique_besoins=Count('id_besoin', distinct=True)
        ).order_by('-reponse_count')
        
        return Response({
            'remontes': list(remonte_stats),
            'total_remontes': remonte_stats.count()
        })
    
    @action(detail=False, methods=['get'])
    def by_besoin(self, request):
        """Réponses groupées par besoin prioritaire"""
        id_besoin = request.query_params.get('id_besoin')
        
        queryset = self.filter_queryset(self.get_queryset())
        
        if id_besoin:
            queryset = queryset.filter(id_besoin=id_besoin)
            serializer = ReponseBesoinSerializer(
                queryset, 
                many=True,
                context={'request': request}
            )
            return Response({
                'id_besoin': id_besoin,
                'count': queryset.count(),
                'reponses': serializer.data
            })
        
        # Grouper par besoin
        besoin_stats = queryset.values('id_besoin').annotate(
            reponse_count=Count('id'),
            unique_remontes=Count('id_remonte', distinct=True)
        ).order_by('-reponse_count')
        
        return Response({
            'besoins': list(besoin_stats),
            'total_besoins': besoin_stats.count()
        })
    
    @action(detail=False, methods=['post'])
    def bulk_create(self, request):
        """
        Création en masse de réponses aux besoins
        
        Body: {
            "id_remonte": 1,
            "id_besoins": [1, 2, 3, 4]
        }
        """
        id_remonte = request.data.get('id_remonte')
        id_besoins = request.data.get('id_besoins', [])
        
        if not id_remonte:
            return Response(
                {'error': 'id_remonte est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not id_besoins or not isinstance(id_besoins, list):
            return Response(
                {'error': 'id_besoins doit être une liste non vide'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        created = []
        errors = []
        
        for id_besoin in id_besoins:
            # Vérifier si existe déjà
            exists = ReponseBesoin.objects.filter(
                id_remonte=id_remonte,
                id_besoin=id_besoin
            ).exists()
            
            if exists:
                errors.append({
                    'id_besoin': id_besoin,
                    'error': 'Existe déjà'
                })
                continue
            
            try:
                reponse = ReponseBesoin.objects.create(
                    id_remonte=id_remonte,
                    id_besoin=id_besoin
                )
                created.append({
                    'id': reponse.id,
                    'id_remonte': reponse.id_remonte,
                    'id_besoin': reponse.id_besoin
                })
            except Exception as e:
                errors.append({
                    'id_besoin': id_besoin,
                    'error': str(e)
                })
        
        return Response({
            'created': created,
            'created_count': len(created),
            'errors': errors,
            'error_count': len(errors)
        }, status=status.HTTP_201_CREATED if created else status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['delete'])
    def bulk_delete(self, request):
        """
        Suppression en masse de réponses aux besoins
        
        Query params: ?id_remonte=1 (supprime toutes les réponses de cette remontée)
        """
        id_remonte = request.query_params.get('id_remonte')
        
        if not id_remonte:
            return Response(
                {'error': 'id_remonte est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        deleted_count, _ = ReponseBesoin.objects.filter(
            id_remonte=id_remonte
        ).delete()
        
        return Response({
            'deleted_count': deleted_count,
            'message': f'{deleted_count} réponse(s) supprimée(s)'
        })
    
    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Réponses récentes"""
        limit = int(request.query_params.get('limit', 20))
        
        recent_reponses = self.get_queryset()[:limit]
        serializer = ReponseBesoinSummarySerializer(recent_reponses, many=True)
        
        return Response({
            'count': recent_reponses.count(),
            'reponses': serializer.data
        })
