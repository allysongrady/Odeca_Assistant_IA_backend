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
        'code_client', 'montant', 'path', 'commentaire',
        'client__nom', 'client__prenom', 'client__email',
        'client_kit_abonnement__id', 'client_kit_abonnement__code_abonnement',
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
        'client_kit_abonnement',
        'user',
        'user.profil_id'
    ]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return InsertStarlinkAbonnementPaiementSerializer
        elif self.action in ['update', 'partial_update']:
            return UpdateStarlinkAbonnementPaiementSerializer
        return StarlinkAbonnementPaiementSerializer
    
    def create(self, request, *args, **kwargs):
        """
        Override create pour gérer l'upload de document lors de la création
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Auto-assign user if not provided
        if 'user' not in serializer.validated_data and request.user.is_authenticated:
            serializer.validated_data['user'] = request.user
            
        instance = serializer.save()
        
        # Retourner la réponse avec le serializer de lecture
        read_serializer = StarlinkAbonnementPaiementSerializer(instance)
        return Response(read_serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['post'])
    def upload_document(self, request):
        """
        Endpoint pour uploader un document de paiement
        """
        if 'document' not in request.FILES:
            return Response(
                {'error': 'Aucun document fourni'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        document = request.FILES['document']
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
        
        # Supprimer l'ancien fichier s'il existe
        if paiement.path and default_storage.exists(paiement.path):
            default_storage.delete(paiement.path)
        
        # Sauvegarder le nouveau fichier
        file_name = f"paiement_{paiement.id}_{document.name}"
        file_path = f"paiements/{file_name}"
        saved_path = default_storage.save(file_path, ContentFile(document.read()))
        
        # S'assurer que le path commence par "media/paiements/"
        if not saved_path.startswith('media/'):
            saved_path = f"media/{saved_path}"
        
        # Mettre à jour le path
        paiement.path = saved_path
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
    
    @action(detail=True, methods=['get'])
    def download_document(self, request, pk=None):
        """
        Endpoint pour télécharger le document d'un paiement
        """
        paiement = self.get_object()
        
        if not paiement.path:
            return Response(
                {'error': 'Aucun document associé à ce paiement'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        if not default_storage.exists(paiement.path):
            return Response(
                {'error': 'Le fichier n\'existe plus sur le serveur'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        from django.http import HttpResponse
        import os
        
        # Ouvrir le fichier
        file = default_storage.open(paiement.path)
        file_name = os.path.basename(paiement.path)
        
        # Créer la réponse HTTP avec le fichier
        response = HttpResponse(file.read(), content_type='application/octet-stream')
        response['Content-Disposition'] = f'attachment; filename="{file_name}"'
        
        return response
    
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