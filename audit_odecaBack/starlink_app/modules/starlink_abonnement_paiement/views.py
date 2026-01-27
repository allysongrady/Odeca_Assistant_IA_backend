from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile
from cafe_app.utils import CustomPagination
from .models import StarlinkAbonnementPaiement
from .serialisers import (
    StarlinkAbonnementPaiementSerializer, 
    InsertStarlinkAbonnementPaiementSerializer,
    UpdateStarlinkAbonnementPaiementSerializer
)
from .filters import StarlinkAbonnementPaiementFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

class StarlinkAbonnementPaiementAPIView(FlexFieldsModelViewSet):
    queryset = StarlinkAbonnementPaiement.objects.all().order_by('-date_insertion')
    serializer_class = StarlinkAbonnementPaiementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = StarlinkAbonnementPaiementFilter
    pagination_class = CustomPagination
    
    # Champs de recherche
    search_fields = [
        'code_client', 'montant', 'path',
        'client__nom', 'client__prenom', 'client__email',
        'user__username', 'user__first_name', 'user__last_name'
    ]
    
    # Champs de tri
    ordering_fields = [
        'id', 'date_insertion', 'date_debut', 'date_fin', 
        'montant', 'code_client'
    ]
    
    # Expansions autorisées
    permit_list_expands = [
        'client',
        'user',
    ]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return InsertStarlinkAbonnementPaiementSerializer
        elif self.action in ['update', 'partial_update']:
            return UpdateStarlinkAbonnementPaiementSerializer
        return StarlinkAbonnementPaiementSerializer
    
    @action(detail=False, methods=['post'])
    def upload_document(self, request):
        """
        Endpoint pour uploader un document de paiement
        """
        if 'file' not in request.FILES:
            return Response(
                {'error': 'Aucun fichier fourni'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        file = request.FILES['file']
        paiement_id = request.data.get('paiement_id')
        
        if not paiement_id:
            return Response(
                {'error': 'ID du paiement requis'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            paiement = StarlinkAbonnementPaiement.objects.get(id=paiement_id)
        except StarlinkAbonnementPaiement.DoesNotExist:
            return Response(
                {'error': 'Paiement non trouvé'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Sauvegarder le fichier
        file_path = f'paiements/{paiement_id}_{file.name}'
        path = default_storage.save(file_path, ContentFile(file.read()))
        
        # Mettre à jour le paiement
        paiement.path = path
        paiement.save()
        
        serializer = self.get_serializer(paiement)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['delete'])
    def remove_document(self, request, pk=None):
        """
        Endpoint pour supprimer le document d'un paiement
        """
        paiement = self.get_object()
        
        if paiement.path:
            # Supprimer le fichier physique
            if default_storage.exists(paiement.path):
                default_storage.delete(paiement.path)
            
            # Supprimer le chemin de la base
            paiement.path = None
            paiement.save()
        
        serializer = self.get_serializer(paiement)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """
        Endpoint pour obtenir des statistiques sur les paiements
        """
        queryset = self.filter_queryset(self.get_queryset())
        
        stats = {
            'total_paiements': queryset.count(),
            'montant_total': sum(p.montant for p in queryset if p.montant),
            'avec_document': queryset.exclude(path__isnull=True).exclude(path__exact='').count(),
            'sans_document': queryset.filter(path__isnull=True).count() + queryset.filter(path__exact='').count(),
        }
        
        return Response(stats, status=status.HTTP_200_OK)