from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import StarlinkMessagerie, StarlinkMessagerieCibles
from .serialisers import (
    StarlinkMessagerieSerializer, 
    StarlinkMessagerieCiblesSerializer,
    EnvoiMessagerieSerializer
)
from ...services.starlink_messagerie_service import StarlinkMessagerieService


class StarlinkMessagerieViewSet(viewsets.ModelViewSet):
    """ViewSet pour gérer les messages Starlink"""
    
    queryset = StarlinkMessagerie.objects.all().order_by('-id')
    serializer_class = StarlinkMessagerieSerializer
    # permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['statut', 'nature', 'priorite']
    search_fields = ['objet', 'contenu', 'nom_expediteur']
    ordering_fields = ['date_envoi', 'id']
    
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
        """
        Endpoint pour créer et envoyer un message aux clients selon des critères
        
        Payload attendu:
        {
            "objet": "Sujet du message",
            "contenu": "Contenu du message",
            "nature": "notification",
            "priorite": "normale",
            "template_path": "chemin/vers/template.html",
            "kits_cibles": [1, 2, 3],  // IDs des type_client
            "abonnements_cibles": [1, 2]  // IDs des type_abonnement
        }
        """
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
        """
        kits_cibles = request.query_params.get('kits_cibles', '')
        abonnements_cibles = request.query_params.get('abonnements_cibles', '')
        
        # Convertir en listes d'entiers
        kits_list = [int(x) for x in kits_cibles.split(',') if x.strip().isdigit()]
        abonnements_list = [int(x) for x in abonnements_cibles.split(',') if x.strip().isdigit()]
        
        if not kits_list and not abonnements_list:
            return Response({
                'message': 'Au moins un critère doit être fourni',
                'clients': [],
                'total': 0
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Récupérer les clients
        clients = StarlinkMessagerieService.get_clients_by_criteria(
            kits_cibles=kits_list if kits_list else None,
            abonnements_cibles=abonnements_list if abonnements_list else None
        )
        
        # Préparer la réponse
        clients_data = []
        for client in clients[:50]:  # Limiter à 50 pour la prévisualisation
            clients_data.append({
                'id': client.id,
                'nom': client.nom,
                'email': client.email,
                'code': client.code,
                'type_client': client.type_client.description if client.type_client else None
            })
        
        return Response({
            'clients': clients_data,
            'total': clients.count(),
            'preview_limit': 50
        }, status=status.HTTP_200_OK)


class StarlinkMessagerieCiblesViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet pour consulter les cibles de messages"""
    
    queryset = StarlinkMessagerieCibles.objects.all().order_by('-id')
    serializer_class = StarlinkMessagerieCiblesSerializer
    # permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['message', 'type_cible', 'statut_envoi']
    search_fields = ['message__objet']
    ordering_fields = ['date_envoi', 'id']