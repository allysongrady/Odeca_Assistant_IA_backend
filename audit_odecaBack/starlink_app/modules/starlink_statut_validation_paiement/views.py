from rest_framework import viewsets, status
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import StarlinkStatutValidationPaiement
from .serialisers import StarlinkStatutValidationPaiementSerializer


class StarlinkStatutValidationPaiementAPIView(viewsets.ModelViewSet):
    """ViewSet pour la gestion des statuts de validation de paiement"""
    
    queryset = StarlinkStatutValidationPaiement.objects.all()
    serializer_class = StarlinkStatutValidationPaiementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']
    
    def list(self, request):
        """Liste tous les statuts de validation"""
        try:
            queryset = self.filter_queryset(self.get_queryset())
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
        """Crée un nouveau statut de validation"""
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                statut = serializer.save()
                return Response({
                    'success': True,
                    'message': 'Statut de validation créé avec succès',
                    'data': serializer.data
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
        """Récupère un statut de validation spécifique"""
        try:
            statut = get_object_or_404(StarlinkStatutValidationPaiement, pk=pk)
            serializer = self.get_serializer(statut)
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
        """Met à jour complètement un statut de validation"""
        try:
            statut = get_object_or_404(StarlinkStatutValidationPaiement, pk=pk)
            serializer = self.get_serializer(statut, data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'success': True,
                    'message': 'Statut de validation mis à jour avec succès',
                    'data': serializer.data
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
        """Met à jour partiellement un statut de validation"""
        try:
            statut = get_object_or_404(StarlinkStatutValidationPaiement, pk=pk)
            serializer = self.get_serializer(statut, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({
                    'success': True,
                    'message': 'Statut de validation mis à jour avec succès',
                    'data': serializer.data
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
        """Supprime un statut de validation"""
        try:
            statut = get_object_or_404(StarlinkStatutValidationPaiement, pk=pk)
            statut_data = self.get_serializer(statut).data
            statut.delete()
            return Response({
                'success': True,
                'message': 'Statut de validation supprimé avec succès',
                'deleted_data': statut_data
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)