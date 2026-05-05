"""Views pour l'historique des paiements."""
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Count, Q
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from .models import StarlinkHistoriquePaiement
from .serialisers import StarlinkHistoriquePaiementSerializer
from .filters import StarlinkHistoriquePaiementFilter


class StarlinkHistoriquePaiementViewSet(
    DynamicExpandMixin,
    FlexFieldsModelViewSet
):
    """
    ViewSet en lecture seule pour l'historique des paiements.
    L'historique est créé automatiquement, pas de création manuelle.
    """
    queryset = StarlinkHistoriquePaiement.objects.select_related(
        'paiement_id',
        'user_id'
    ).all()
    serializer_class = StarlinkHistoriquePaiementSerializer
    filterset_class = StarlinkHistoriquePaiementFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['commentaire_action', 'num_facture']
    ordering_fields = ['date_action', 'id']
    ordering = ['-date_action']
    http_method_names = ['get', 'head', 'options']  # Lecture seule

    # Champs autorisés pour l'expansion
    permit_list_expands = [
        'paiement_id',
        'paiement_id.client_id',
        'paiement_id.client_id.type_client',
        'paiement_id.client_id.nature_client_id',
        'paiement_id.user_id',
        'paiement_id.user_id.profil_id',
        'paiement_id.user_id.fonction_id',
        'paiement_id.client_kit_abonnement_id',
        'paiement_id.client_kit_abonnement_id.type_kit',
        'paiement_id.client_kit_abonnement_id.type_abonnement',
        'paiement_id.client_kit_abonnement_id.client_id',
        'paiement_id.echeance_id',
        'paiement_id.statut_validation_paiement_id',
        'user_id',
        'user_id.profil_id',
        'user_id.fonction_id',
    ]

    def list(self, request):
        """Liste tous les historiques avec filtres et pagination."""
        try:
            queryset = self.filter_queryset(self.get_queryset())

            # Pagination
            page = self.paginate_queryset(queryset)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response(serializer.data)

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

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """Statistiques sur l'historique des paiements."""
        try:
            queryset = self.filter_queryset(self.get_queryset())

            # Stats par action
            stats_par_action = queryset.values('action').annotate(
                count=Count('id')
            ).order_by('-count')

            # Stats par utilisateur
            stats_par_user = queryset.values(
                'user_id',
                'user_id__username'
            ).annotate(
                count=Count('id')
            ).order_by('-count')[:10]

            return Response({
                'success': True,
                'stats': {
                    'total': queryset.count(),
                    'par_action': list(stats_par_action),
                    'top_utilisateurs': list(stats_par_user),
                }
            })
        except Exception as e:
            return Response({
                'success': False,
                'error': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    @action(detail=False, methods=['get'], url_path='paiement/(?P<paiement_id>[^/.]+)')
    def by_paiement(self, request, paiement_id=None):
        """Récupère l'historique d'un paiement spécifique."""
        try:
            queryset = self.get_queryset().filter(paiement_id=paiement_id)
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
