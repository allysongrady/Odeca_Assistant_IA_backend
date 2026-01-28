from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from .models import StarlinkEcheance
from .serialisers import (
    StarlinkEcheanceSerializer,
    CreateStarlinkEcheanceSerializer,
    UpdateStarlinkEcheanceSerializer
)


class StarlinkEcheanceAPIView(viewsets.ModelViewSet):
    """
    ViewSet pour gérer les échéances Starlink
    
    Endpoints disponibles:
    - GET /starlink_echeance/ : Liste toutes les échéances
    - POST /starlink_echeance/ : Crée une nouvelle échéance
    - GET /starlink_echeance/{id}/ : Récupère une échéance spécifique
    - PUT /starlink_echeance/{id}/ : Met à jour une échéance
    - PATCH /starlink_echeance/{id}/ : Met à jour partiellement une échéance
    - DELETE /starlink_echeance/{id}/ : Supprime une échéance
    """
    
    queryset = StarlinkEcheance.objects.all()
    serializer_class = StarlinkEcheanceSerializer
    
    def get_serializer_class(self):
        """Retourne le serializer approprié selon l'action"""
        if self.action == 'create':
            return CreateStarlinkEcheanceSerializer
        elif self.action in ['update', 'partial_update']:
            return UpdateStarlinkEcheanceSerializer
        return StarlinkEcheanceSerializer
    
    def list(self, request):
        """Liste toutes les échéances"""
        try:
            queryset = self.get_queryset()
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
        """Crée une nouvelle échéance"""
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                echeance = serializer.save()
                response_serializer = StarlinkEcheanceSerializer(echeance)
                return Response({
                    'success': True,
                    'message': 'Échéance créée avec succès',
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
        """Récupère une échéance spécifique"""
        try:
            echeance = get_object_or_404(StarlinkEcheance, pk=pk)
            serializer = self.get_serializer(echeance)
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
        """Met à jour complètement une échéance"""
        try:
            echeance = get_object_or_404(StarlinkEcheance, pk=pk)
            serializer = self.get_serializer(echeance, data=request.data)
            if serializer.is_valid():
                echeance = serializer.save()
                response_serializer = StarlinkEcheanceSerializer(echeance)
                return Response({
                    'success': True,
                    'message': 'Échéance mise à jour avec succès',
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
        """Met à jour partiellement une échéance"""
        try:
            echeance = get_object_or_404(StarlinkEcheance, pk=pk)
            serializer = self.get_serializer(echeance, data=request.data, partial=True)
            if serializer.is_valid():
                echeance = serializer.save()
                response_serializer = StarlinkEcheanceSerializer(echeance)
                return Response({
                    'success': True,
                    'message': 'Échéance mise à jour avec succès',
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
        """Supprime une échéance"""
        try:
            echeance = get_object_or_404(StarlinkEcheance, pk=pk)
            echeance_data = StarlinkEcheanceSerializer(echeance).data
            echeance.delete()
            return Response({
                'success': True,
                'message': 'Échéance supprimée avec succès',
                'deleted_data': echeance_data
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)