from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_flex_fields.views import FlexFieldsModelViewSet

from .models import StarlinkMessagerie, StarlinkMessagerieCibles
from .serialisers import (
    StarlinkMessagerieSerializer, 
    StarlinkMessagerieCiblesSerializer,
    EnvoiMessagerieSerializer
)
from ...services.starlink_messagerie_service import StarlinkMessagerieService


class StarlinkMessagerieViewSet(FlexFieldsModelViewSet):
    """ViewSet pour gérer les messages Starlink avec expands et filtres"""
    
    queryset = StarlinkMessagerie.objects.all().order_by('-id')
    serializer_class = StarlinkMessagerieSerializer
    # permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    # Permettre les expands sur les listes
    permit_list_expands = ['auteur','auteur.client_id','auteur.profil_id',
     'nature_client', 'cibles']
    
    # Filtres disponibles
    filterset_fields = {
        'statut': ['exact', 'in'],
        'nature': ['exact', 'icontains'],
        'priorite': ['exact', 'in'],
        'auteur': ['exact'],
        'nature_client': ['exact', 'in'],
        'date_envoi': ['exact', 'gte', 'lte', 'range'],
        'id': ['exact', 'in', 'gte', 'lte'],
    }
    
    # Recherche textuelle
    search_fields = [
        'objet', 
        'contenu', 
        'nom_expediteur', 
        'email_expediteur',
        'nature',
        'auteur__nom',
        'auteur__prenom',
        'nature_client__description'
    ]
    
    # Tri disponible
    ordering_fields = [
        'id',
        'date_envoi', 
        'objet',
        'statut',
        'priorite',
        'nature'
    ]
    
    # Tri par défaut
    ordering = ['-id']
    
    def get_serializer_class(self):
        """Retourne le bon serializer selon l'action"""
        if self.action == 'envoyer_message':
            return EnvoiMessagerieSerializer
        return super().get_serializer_class()
    
    def perform_create(self, serializer):
        """Associer l'auteur lors de la création"""
        serializer.save(auteur=self.request.user if self.request.user.is_authenticated else None)
    
    @action(detail=False, methods=['post'], url_path='envoyer-message')
    def envoyer_message(self, request):
        
        serializer = EnvoiMessagerieSerializer(data=request.data)
        
        if not serializer.is_valid():
            return Response(
                {
                    'success': False,
                    'message': 'Données invalides',
                    'errors': serializer.errors
                },
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Traiter l'envoi du message
        result = StarlinkMessagerieService.create_and_send_message(
            data=serializer.validated_data,
            auteur=request.user if request.user.is_authenticated else None
        )
        
        if result['success']:
            return Response(result, status=status.HTTP_201_CREATED)
        else:
            return Response(result, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'], url_path='statistiques')
    def statistiques(self, request, pk=None):
        """Récupère les statistiques d'envoi pour un message"""
        stats = StarlinkMessagerieService.get_message_statistics(pk)
        
        if stats is None:
            return Response(
                {'message': 'Message non trouvé'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        return Response(stats, status=status.HTTP_200_OK)
    
    @action(detail=True, methods=['post'], url_path='renvoyer')
    def renvoyer(self, request, pk=None):
        """Renvoie les emails en échec pour un message"""
        try:
            message = self.get_object()
            result = StarlinkMessagerieService.send_emails_to_targets(message)
            
            return Response({
                'success': True,
                'message': 'Renvoi traité',
                'statistiques': result
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'success': False,
                'message': f'Erreur lors du renvoi: {str(e)}'
            }, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'], url_path='preview-clients')
    def preview_clients(self, request):
        """
        Prévisualise les clients qui seraient ciblés par les critères
        
        Query params:
        - kits_cibles: IDs des type_client (comma-separated)
        - abonnements_cibles: IDs des type_abonnement (comma-separated)
        - nature_client_cibles: IDs des nature_client (comma-separated)
        """
        kits_cibles = request.query_params.get('kits_cibles', '')
        abonnements_cibles = request.query_params.get('abonnements_cibles', '')
        nature_client_cibles = request.query_params.get('nature_client_cibles', '')
        
        # Convertir en listes d'entiers
        kits_list = [int(x) for x in kits_cibles.split(',') if x.strip().isdigit()]
        abonnements_list = [int(x) for x in abonnements_cibles.split(',') if x.strip().isdigit()]
        nature_client_list = [int(x) for x in nature_client_cibles.split(',') if x.strip().isdigit()]
        
        if not kits_list and not abonnements_list and not nature_client_list:
            # Aucun critère fourni = tous les clients
            clients = StarlinkMessagerieService.get_clients_by_criteria()
        else:
            # Récupérer les clients selon les critères
            clients = StarlinkMessagerieService.get_clients_by_criteria(
                kits_cibles=kits_list if kits_list else None,
                abonnements_cibles=abonnements_list if abonnements_list else None,
                nature_client_cibles=nature_client_list if nature_client_list else None
            )
        
        # Préparer la réponse
        clients_data = []
        for client in clients[:50]:  # Limiter à 50 pour la prévisualisation
            clients_data.append({
                'id': client.id,
                'nom': client.nom,
                'email': client.email,
                'code': client.code,
                'type_client': client.type_client.description if client.type_client else None,
                'nature_client': client.nature_client.description if client.nature_client else None
            })
        
        return Response({
            'clients': clients_data,
            'total': clients.count(),
            'preview_limit': 50,
            'message': 'Tous les clients' if not kits_list and not abonnements_list and not nature_client_list else 'Clients filtrés'
        }, status=status.HTTP_200_OK)


class StarlinkMessagerieCiblesViewSet(FlexFieldsModelViewSet):
    """ViewSet pour consulter les cibles de messages avec expands et filtres"""
    
    queryset = StarlinkMessagerieCibles.objects.all().order_by('-id')
    serializer_class = StarlinkMessagerieCiblesSerializer
    # permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    
    # Permettre les expands sur les listes
    permit_list_expands = ['message', 'cible_id']
    
    # Filtres disponibles
    filterset_fields = {
        'message': ['exact'],
        'type_cible': ['exact', 'in'],
        'statut_envoi': ['exact', 'in'],
        'cible_id': ['exact', 'in'],
        'date_envoi': ['exact', 'gte', 'lte', 'range'],
        'id': ['exact', 'in', 'gte', 'lte'],
    }
    
    # Recherche textuelle
    search_fields = [
        'message__objet',
        'type_cible',
        'statut_envoi',
        'erreur'
    ]
    
    # Tri disponible
    ordering_fields = [
        'id',
        'date_envoi',
        'statut_envoi',
        'type_cible'
    ]
    
    # Tri par défaut
    ordering = ['-id']