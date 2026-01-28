from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import starlink_abonnement_paiement
from .filters import StarlinkAbonnementPaiementFilter
from .serialisers import (
    StarlinkAbonnementPaiementSerializer,
    CreateStarlinkAbonnementPaiementSerializer,
    UpdateStarlinkAbonnementPaiementSerializer,
    SimpleStarlinkAbonnementPaiementSerializer
)


class StarlinkAbonnementPaiementAPIView(viewsets.ModelViewSet):
   
    
    queryset = starlink_abonnement_paiement.objects.all()
    serializer_class = StarlinkAbonnementPaiementSerializer
    filterset_class = StarlinkAbonnementPaiementFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['code_client', 'commentaire']
    ordering_fields = ['date_insertion', 'montant', 'id']
    ordering = ['-date_insertion']
    
    # Champs autorisés pour l'expansion
    permit_list_expands = [
        'client_id',
        'user_id', 
        'client_kit_abonnement_id',
        'echeance_id'
    ]
    
    def get_serializer_class(self):
        """Retourne le serializer approprié selon l'action"""
        if self.action == 'create':
            return CreateStarlinkAbonnementPaiementSerializer
        elif self.action in ['update', 'partial_update']:
            return UpdateStarlinkAbonnementPaiementSerializer
        return StarlinkAbonnementPaiementSerializer
    
    def list(self, request):
        """Liste tous les paiements avec filtres et pagination"""
        try:
            queryset = self.filter_queryset(self.get_queryset())
            
            # Pagination
            page = self.paginate_queryset(queryset)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response({
                    'success': True,
                    'results': serializer.data
                })
            
            serializer = self.get_serializer(queryset, many=True)
            return Response({
                'success': True,
                'count': queryset.count(),
                'results': serializer.data
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def create(self, request):
        """Crée un nouveau paiement"""
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                paiement = serializer.save()
                response_serializer = SimpleStarlinkAbonnementPaiementSerializer(paiement)
                return Response({
                    'success': True,
                    'message': 'Paiement créé avec succès',
                    'data': response_serializer.data
                }, status=status.HTTP_201_CREATED)
            return Response({
                'success': False,
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def retrieve(self, request, pk=None):
        """Récupère un paiement spécifique"""
        try:
            paiement = get_object_or_404(starlink_abonnement_paiement, pk=pk)
            serializer = self.get_serializer(paiement)
            return Response({
                'success': True,
                'data': serializer.data
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def update(self, request, pk=None):
        """Met à jour complètement un paiement"""
        try:
            paiement = get_object_or_404(starlink_abonnement_paiement, pk=pk)
            serializer = self.get_serializer(paiement, data=request.data)
            if serializer.is_valid():
                paiement = serializer.save()
                response_serializer = SimpleStarlinkAbonnementPaiementSerializer(paiement)
                return Response({
                    'success': True,
                    'message': 'Paiement mis à jour avec succès',
                    'data': response_serializer.data
                })
            return Response({
                'success': False,
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def partial_update(self, request, pk=None):
        """Met à jour partiellement un paiement"""
        try:
            paiement = get_object_or_404(starlink_abonnement_paiement, pk=pk)
            serializer = self.get_serializer(paiement, data=request.data, partial=True)
            if serializer.is_valid():
                paiement = serializer.save()
                response_serializer = SimpleStarlinkAbonnementPaiementSerializer(paiement)
                return Response({
                    'success': True,
                    'message': 'Paiement mis à jour avec succès',
                    'data': response_serializer.data
                })
            return Response({
                'success': False,
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def destroy(self, request, pk=None):
        """Supprime un paiement"""
        try:
            paiement = get_object_or_404(starlink_abonnement_paiement, pk=pk)
            paiement_data = SimpleStarlinkAbonnementPaiementSerializer(paiement).data
            paiement.delete()
            return Response({
                'success': True,
                'message': 'Paiement supprimé avec succès',
                'deleted_data': paiement_data
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Statistiques des paiements"""
        try:
            queryset = self.filter_queryset(self.get_queryset())
            
            stats = {
                'total_paiements': queryset.count(),
                'montant_total': sum(p.montant for p in queryset if p.montant),
                'montant_moyen': queryset.aggregate(
                    avg_montant=Avg('montant')
                )['avg_montant'] or 0,
                'paiements_par_echeance': {}
            }
            
            # Statistiques par échéance
            from django.db.models import Count, Sum, Avg
            echeances_stats = queryset.values(
                'echeance_id__description'
            ).annotate(
                count=Count('id'),
                total=Sum('montant')
            )
            
            for stat in echeances_stats:
                echeance = stat['echeance_id__description'] or 'Non défini'
                stats['paiements_par_echeance'][echeance] = {
                    'count': stat['count'],
                    'total': stat['total'] or 0
                }
            
            return Response({
                'success': True,
                'stats': stats
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)