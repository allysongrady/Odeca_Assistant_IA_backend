from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.core.files.storage import default_storage
from django.conf import settings
import os
import uuid
from .models import starlink_abonnement_paiement
from .filters import StarlinkAbonnementPaiementFilter
from .serialisers import (
    StarlinkAbonnementPaiementSerializer,
    CreateStarlinkAbonnementPaiementSerializer,
    UpdateStarlinkAbonnementPaiementSerializer,
    SimpleStarlinkAbonnementPaiementSerializer
)


from django.db.models import Sum, Count, Q
from django.db.models.functions import Coalesce
from rest_framework.views import APIView
from .models import starlink_abonnement_paiement
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement

class StarlinkAbonnementPaiementAPIView(viewsets.ModelViewSet):
   
    
    queryset = starlink_abonnement_paiement.objects.all()
    serializer_class = StarlinkAbonnementPaiementSerializer
    filterset_class = StarlinkAbonnementPaiementFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['code_client', 'commentaire']
    ordering_fields = ['date_insertion', 'montant', 'id']
    ordering = ['-date_insertion']
    
    # Champs de filtrage disponibles via URL parameters
    filterset_fields = [
        'client_id',
        'client_id__type_client',
        'client_id__nature_client_id',
        'user_id',
        'user_id__profil_id',
        'user_id__fonction_id',
        'client_kit_abonnement_id',
        'client_kit_abonnement_id__type_kit',
        'client_kit_abonnement_id__type_abonnement',
        'client_kit_abonnement_id__client_id',
        'client_kit_abonnement_id__client_id__type_client',
        'client_kit_abonnement_id__client_id__nature_client_id',
        'client_kit_abonnement_id__statut',
        'echeance_id',
        'statut_validation_paiement_id',
        'source',
    ]
    
    # Champs autorisés pour l'expansion
    permit_list_expands = [
         'client_id',
    'client_id.type_client',
    'client_id.nature_client_id',
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
    'client_kit_abonnement_id',
    'client_kit_abonnement_id.type_kit',
    'client_kit_abonnement_id.type_abonnement',
    'client_kit_abonnement_id.client_id',
    'client_kit_abonnement_id.client_id.type_client',
    'client_kit_abonnement_id.client_id.nature_client_id',
    'echeance_id',
    'statut_validation_paiement_id',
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
    
    def _handle_document_upload(self, request, paiement):
        """Gère l'upload du document et met à jour le champ path"""
        document = request.FILES.get('document')
        if document:
            # Créer le dossier paiements s'il n'existe pas
            paiements_dir = os.path.join(settings.MEDIA_ROOT, 'paiements')
            os.makedirs(paiements_dir, exist_ok=True)
            
            # Générer un nom de fichier unique
            file_extension = os.path.splitext(document.name)[1]
            unique_filename = f"paiement_{paiement.id}_{uuid.uuid4().hex[:8]}{file_extension}"
            
            # Chemin relatif pour la base de données
            relative_path = os.path.join('paiements', unique_filename)
            
            # Sauvegarder le fichier
            file_path = default_storage.save(relative_path, document)
            
            # Mettre à jour le champ path avec l'URL complète
            paiement.path = f"/media/{file_path}"
            paiement.save(update_fields=['path'])
            
            return file_path
        return None
    
    def create(self, request):
        """Crée un nouveau paiement avec gestion de l'upload de document"""
        try:
            serializer = self.get_serializer(data=request.data)
            if serializer.is_valid():
                paiement = serializer.save()
                
                # Gérer l'upload du document après la création
                self._handle_document_upload(request, paiement)
                
                # Recharger l'objet pour avoir le path mis à jour
                paiement.refresh_from_db()
                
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
        """Met à jour complètement un paiement avec gestion de l'upload de document"""
        try:
            paiement = get_object_or_404(starlink_abonnement_paiement, pk=pk)
            
            serializer = self.get_serializer(paiement, data=request.data)
            if serializer.is_valid():
                paiement = serializer.save()
                
                # Gérer l'upload du document après la mise à jour
                self._handle_document_upload(request, paiement)
                
                # Recharger l'objet pour avoir le path mis à jour
                paiement.refresh_from_db()
                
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
        """Met à jour partiellement un paiement avec gestion de l'upload de document"""
        try:
            paiement = get_object_or_404(starlink_abonnement_paiement, pk=pk)
            
            serializer = self.get_serializer(paiement, data=request.data, partial=True)
            if serializer.is_valid():
                paiement = serializer.save()
                
                # Gérer l'upload du document après la mise à jour
                self._handle_document_upload(request, paiement)
                
                # Recharger l'objet pour avoir le path mis à jour
                paiement.refresh_from_db()
                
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
            



from django.db.models import Sum, Count, Q
from django.db.models.functions import Coalesce
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import starlink_abonnement_paiement
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement


class StarlinkDashboardStatAPIView(APIView):

    def get(self, request):
        echeance_id = request.GET.get("echeance_id")
        annee = request.GET.get("annee")

        # ------------------------------------------------------------------
        # FILTRES COMMUNS
        # ------------------------------------------------------------------
        filtres = Q()
        if echeance_id:
            filtres &= Q(echeance_id=echeance_id)
        if annee:
            filtres &= Q(date_insertion__year=annee)

        # ------------------------------------------------------------------
        # 1️⃣ STATISTIQUES KITS (SANS NULL)
        # ------------------------------------------------------------------
        kits_qs = StarlinkClientKitAbonnement.objects.filter(
            type_abonnement__isnull=False
        ).select_related("type_abonnement")

        kits_total = kits_qs.aggregate(
            total_kits=Count("id"),
            total_prix_bif=Coalesce(Sum("type_abonnement__prix_bif"), 0.0)
        )

        kits_par_abonnement = (
            kits_qs
            .values(
                "type_abonnement__id",
                "type_abonnement__description",
            )
            .annotate(
                nombre_kits=Count("id"),
                total_prix_bif=Coalesce(Sum("type_abonnement__prix_bif"), 0.0)
            )
            .order_by("type_abonnement__description")
        )

        # ------------------------------------------------------------------
        # 2️⃣ PAIEMENTS (SANS 'type_abonnement' NULL) + DISTINCT CLIENT KIT
        # ------------------------------------------------------------------
        paiements_qs = starlink_abonnement_paiement.objects.filter(
            client_kit_abonnement_id__type_abonnement__isnull=False
        ).select_related(
            "client_kit_abonnement_id__type_abonnement"
        )

        # PAIEMENTS PAYÉS (FILTRES)
        paiements_filtres = paiements_qs.filter(filtres)

        paiements_total = paiements_filtres.aggregate(
            total_paiements=Count("client_kit_abonnement_id", distinct=True),
            total_prix_bif=Coalesce(
                Sum("client_kit_abonnement_id__type_abonnement__prix_bif"), 0.0
            ),
        )

        paiements_par_abonnement = (
            paiements_filtres
            .values(
                "client_kit_abonnement_id__type_abonnement__id",
                "client_kit_abonnement_id__type_abonnement__description",
            )
            .annotate(
                nombre_paiements=Count("client_kit_abonnement_id", distinct=True),
                total_prix_bif=Coalesce(
                    Sum("client_kit_abonnement_id__type_abonnement__prix_bif"), 0.0
                ),
            )
            .order_by(
                "client_kit_abonnement_id__type_abonnement__description"
            )
        )

        # ------------------------------------------------------------------
        # 3️⃣ NON PAYÉS (DISTINCT CLIENT KIT)
        # ------------------------------------------------------------------
        non_payes_qs = paiements_qs.filter(~filtres)

        non_payes = non_payes_qs.aggregate(
            total_non_payes=Count("client_kit_abonnement_id", distinct=True),
            total_prix_bif_non_payes=Coalesce(
                Sum("client_kit_abonnement_id__type_abonnement__prix_bif"), 0.0
            ),
        )

        # ------------------------------------------------------------------
        # RESPONSE
        # ------------------------------------------------------------------
        return Response({
            "kits_statistiques": {
                "total_kits": kits_total["total_kits"],
                "total_prix_bif": kits_total["total_prix_bif"],
                "par_type_abonnement": kits_par_abonnement
            },
            "paiements_statistiques": {
                "total_paiements": paiements_total["total_paiements"],
                "total_prix_bif": paiements_total["total_prix_bif"],
                "par_type_abonnement": paiements_par_abonnement,
                "no_payer": non_payes
            }
        })


# class StarlinkDashboardStatAPIView(APIView):

#     def get(self, request):
#         echeance_id = request.GET.get("echeance_id")
#         annee = request.GET.get("annee")

#         # ------------------------------------------------------------------
#         # STATISTIQUES KITS
#         # ------------------------------------------------------------------
#         kits_qs = StarlinkClientKitAbonnement.objects.select_related("type_abonnement")

#         kits_total = kits_qs.aggregate(
#             total_kits=Count("id"),
#             total_prix_bif=Coalesce(Sum("type_abonnement__prix_bif"), 0.0)
#         )

#         kits_par_abonnement = (
#             kits_qs
#             .values(
#                 "type_abonnement__id",
#                 "type_abonnement__description",
#             )
#             .annotate(
#                 nombre_kits=Count("id"),
#                 total_prix_bif=Coalesce(Sum("type_abonnement__prix_bif"), 0.0)
#             )
#             .order_by("type_abonnement__description")
#         )

#         # ------------------------------------------------------------------
#         # PAIEMENTS PAYÉS (FILTRÉS)
#         # ------------------------------------------------------------------
#         paiements_qs = starlink_abonnement_paiement.objects.select_related(
#             "client_kit_abonnement_id__type_abonnement"
#         )

#         filtres = Q()
#         if echeance_id:
#             filtres &= Q(echeance_id=echeance_id)
#         if annee:
#             filtres &= Q(date_insertion__year=annee)

#         paiements_filtres = paiements_qs.filter(filtres)

#         paiements_total = paiements_filtres.aggregate(
#             total_paiements=Count("id"),
#             total_prix_bif=Coalesce(
#                 Sum("client_kit_abonnement_id__type_abonnement__prix_bif"), 0.0
#             ),
#         )

#         paiements_par_abonnement = (
#             paiements_filtres
#             .values(
#                 "client_kit_abonnement_id__type_abonnement__id",
#                 "client_kit_abonnement_id__type_abonnement__description",
#             )
#             .annotate(
#                 nombre_paiements=Count("id"),
#                 total_prix_bif=Coalesce(
#                     Sum("client_kit_abonnement_id__type_abonnement__prix_bif"), 0.0
#                 ),
#             )
#             .order_by(
#                 "client_kit_abonnement_id__type_abonnement__description"
#             )
#         )

#         # ------------------------------------------------------------------
#         # NON PAYÉS (NOT MATCH FILTRES) — OPTIMISÉ SQL
#         # ------------------------------------------------------------------
#         non_payes_qs = starlink_abonnement_paiement.objects.exclude(echeance_id=echeance_id, date_insertion__year=annee)

#         non_payes = non_payes_qs.aggregate(
#             total_non_payes=Count("id"),
#             total_prix_bif_non_payes=Coalesce(
#                 Sum("client_kit_abonnement_id__type_abonnement__prix_bif"), 0.0
#             ),
#         )

#         # ------------------------------------------------------------------
#         #RESPONSE
#         # ------------------------------------------------------------------
#         return Response({
#             "kits_statistiques": {
#                 "total_kits": kits_total["total_kits"],
#                 "total_prix_bif": kits_total["total_prix_bif"],
#                 "par_type_abonnement": kits_par_abonnement
#             },
#             "paiements_statistiques": {
#                 "total_paiements": paiements_total["total_paiements"],
#                 "total_prix_bif": paiements_total["total_prix_bif"],
#                 "par_type_abonnement": paiements_par_abonnement,
#                 "no_payer": non_payes
#             }
#         })
