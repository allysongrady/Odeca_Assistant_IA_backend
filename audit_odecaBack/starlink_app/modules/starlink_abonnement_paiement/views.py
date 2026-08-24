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


from rest_framework.pagination import PageNumberPagination
from django.db.models import Sum, Count, Q, F
from django.db.models.functions import Coalesce
from rest_framework.views import APIView
from .models import starlink_abonnement_paiement
from ..starlink_client_kit_abonnement.models import StarlinkClientKitAbonnement
from starlink_app.modules.starlink_client_kit_abonnement.serialisers import StarlinkClientKitAbonnementSerializer
from starlink_app.modules.starlink_facture.serialisers import I_starlink_factureSerializer
from starlink_app.modules.starlink_facture.models import starlink_facture
import json
from django.db import transaction
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
import re
from starlink_app.services.ebms_client import EBMSError, send_starlink_invoice_to_ebms


@api_view(['POST'])
def insert_abonnement_paiement_starlink(request):
    try:
        with transaction.atomic():

            dataAll = request.data

            # =========================
            # VALIDATION DES CHAMPS
            # =========================
            client_id = dataAll.get("client_id")
            facture_id = dataAll.get("facture_id")
            echeance_id = dataAll.get("echeance_id")
            montant_total = dataAll.get("montant_total")

            if not all([client_id, facture_id, echeance_id]):
                return Response(
                    {"error": "client_id, facture_id et echeance_id sont requis"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            try:
                client_id = int(client_id)
                facture_id = int(facture_id)
                echeance_id = int(echeance_id)
                montant_total = float(montant_total or 0)
            except (ValueError, TypeError):
                return Response(
                    {"error": "Format des champs invalide"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            ebms_payload = dataAll.get("ebms_payload")
            if isinstance(ebms_payload, str):
                try:
                    ebms_payload = json.loads(ebms_payload)
                except json.JSONDecodeError:
                    return Response(
                        {"error": "Format ebms_payload invalide"},
                        status=status.HTTP_400_BAD_REQUEST
                    )

            # =========================
            # PARSE KITS (SUPPORT 2 CAS)
            # =========================

            kits = []

            # 🔹 CAS 1 : JSON.stringify(kits)
            kits_raw = dataAll.get("kits")
            if kits_raw:
                try:
                    kits = json.loads(kits_raw) if isinstance(kits_raw, str) else kits_raw
                except Exception:
                    kits = []

            # 🔹 CAS 2 : multipart style → kits[0][kit_id]
            if not kits:
                pattern = re.compile(r"kits\[(\d+)\]\[(\w+)\]")
                temp = {}

                for key, value in dataAll.items():
                    match = pattern.match(key)
                    if match:
                        index, field = match.groups()

                        if index not in temp:
                            temp[index] = {}

                        temp[index][field] = value

                kits = list(temp.values())

            if not kits:
                return Response(
                    {"error": "Aucun kit fourni"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # =========================
            # INSERT PAIEMENTS
            # =========================
            paiement_for_ebms = None
            for item in kits:
                try:
                    kit_id = int(item.get("kit_id"))
                    price_ttc = float(item.get("price_ttc"))

                    # Récupérer le type_abonnement_id à partir du client_kit_abonnement
                    type_abonnement_id = None
                    try:
                        kit = StarlinkClientKitAbonnement.objects.get(id=kit_id)
                        if kit.type_abonnement:
                            type_abonnement_id = kit.type_abonnement.id
                    except StarlinkClientKitAbonnement.DoesNotExist:
                        pass

                except (TypeError, ValueError):
                    continue

                data = {
                    "client_kit_abonnement_id": kit_id,
                    "montant": price_ttc,
                    "client_id": client_id,
                    "facture_id": facture_id,
                    "echeance_id": echeance_id,
                    "statut_validation_paiement_id": 2,
                    "commentaire": dataAll.get("commentaire"),
                    "source": dataAll.get("source"),
                    "path": request.FILES.get("preuve_paiement"),
                }

                # Ajouter type_abonnement_id s'il existe
                if type_abonnement_id:
                    data["type_abonnement_id"] = type_abonnement_id

                serializer_ = SimpleStarlinkAbonnementPaiementSerializer(data=data)
                serializer_.is_valid(raise_exception=True)
                paiement = serializer_.save()
                if paiement_for_ebms is None:
                    paiement_for_ebms = paiement

            # =========================
            # UPDATE FACTURE
            # =========================
            try:
                getFacture = starlink_facture.objects.get(id=facture_id)
            except starlink_facture.DoesNotExist:
                return Response(
                    {"error": "Facture introuvable"},
                    status=status.HTTP_404_NOT_FOUND
                )

            data_facture = {
                "montant_payer": (getFacture.montant_payer or 0) + montant_total,
                "preuve_paiement": request.FILES.get("preuve_paiement"),
                "date_paiement": timezone.now(),
                "statut_id": 2,
            }

            serializer_facture = I_starlink_factureSerializer(
                getFacture,
                data=data_facture,
                partial=True
            )
            serializer_facture.is_valid(raise_exception=True)
            facture = serializer_facture.save()

            # En cas d'echec eBMS, le paiement local reste enregistre et la
            # facture reste eligible a un nouvel envoi (is_integre_obr=False).
            ebms_result = None
            ebms_error = None
            if not facture.is_integre_obr:
                try:
                    ebms_result = send_starlink_invoice_to_ebms(
                        facture=facture,
                        paiement=paiement_for_ebms,
                        payload_override=ebms_payload,
                    )
                    facture.is_integre_obr = True
                    facture.save(update_fields=["is_integre_obr"])
                except EBMSError as exc:
                    ebms_error = str(exc)

            return Response(
                {
                    "message": "Paiement enregistré avec succès",
                    "is_integre_obr": facture.is_integre_obr,
                    "ebms": ebms_result,
                    "ebms_error": ebms_error,
                },
                status=status.HTTP_201_CREATED
            )

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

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
        'type_abonnement_id',
        'type_abonnement_id__description',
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
    'type_abonnement_id',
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



@api_view(['POST'])
def traiter_paiement(request):
    """
    Traite un paiement (validation ou refus) :

    Action 'valider' :
      - paiement.statut_validation_paiement_id → 1
      - facture.statut_id → 3

    Action 'refuser' :
      - paiement.statut_validation_paiement_id → 3
      - facture.statut_id → 5

    Dans tous les cas : le signal post_save insère automatiquement dans
    starlink_historique_paiement. Le commentaire du payload est stocké
    sur l'instance via un attribut temporaire (_commentaire_action) que
    le signal peut lire.

    Payload : paiement_id, facture_id, action ('valider' ou 'refuser'), commentaire
    """
    try:
        with transaction.atomic():
            paiement_id = request.data.get("paiement_id")
            facture_id  = request.data.get("facture_id")
            action      = request.data.get("action", "").lower()
            commentaire = request.data.get("commentaire", "")

            if not paiement_id or not facture_id:
                return Response(
                    {"error": "paiement_id et facture_id sont requis"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            if action not in ['valider', 'refuser']:
                return Response(
                    {"error": "action doit être 'valider' ou 'refuser'"},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # --- Récupération du paiement ---
            try:
                paiement = starlink_abonnement_paiement.objects.get(id=paiement_id)
            except starlink_abonnement_paiement.DoesNotExist:
                return Response({"error": "Paiement introuvable"}, status=status.HTTP_404_NOT_FOUND)

            # --- Récupération de la facture ---
            try:
                facture = starlink_facture.objects.get(id=facture_id)
            except starlink_facture.DoesNotExist:
                return Response({"error": "Facture introuvable"}, status=status.HTTP_404_NOT_FOUND)

            # --- Traitement selon l'action ---
            ebms_result = None
            if action == 'valider':
                paiement.statut_validation_paiement_id_id = 1
                facture.statut_id_id = 3
                message = "Paiement validé avec succès"

                ebms_payload = request.data.get("ebms_payload")
                if isinstance(ebms_payload, str):
                    try:
                        ebms_payload = json.loads(ebms_payload)
                    except json.JSONDecodeError:
                        return Response(
                            {"error": "Format ebms_payload invalide"},
                            status=status.HTTP_400_BAD_REQUEST
                        )

                if not facture.is_integre_obr:
                    try:
                        ebms_result = send_starlink_invoice_to_ebms(
                            facture=facture,
                            paiement=paiement,
                            payload_override=ebms_payload,
                        )
                        facture.is_integre_obr = True
                    except EBMSError as exc:
                        return Response(
                            {
                                "error": "La validation eBMS a échoué",
                                "details": str(exc),
                            },
                            status=status.HTTP_502_BAD_GATEWAY
                        )
            else:
                paiement.statut_validation_paiement_id_id = 3
                facture.statut_id_id = 5
                message = "Paiement refusé avec succès"

            # Attacher le commentaire et l'user sur l'instance pour que le signal le lise
            paiement._commentaire_action = f"[{action}] {commentaire}".strip()
            paiement._user_action = request.user if request.user.is_authenticated else None

            paiement.save(update_fields=["statut_validation_paiement_id"])
            facture_update_fields = ["statut_id"]
            if action == "valider" and facture.is_integre_obr:
                facture_update_fields.append("is_integre_obr")
            facture.save(update_fields=facture_update_fields)
            # ↑ Le signal post_save sur paiement insère automatiquement l'historique

            return Response(
                {"message": message, "action": action, "ebms": ebms_result},
                status=status.HTTP_200_OK
            )

    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class FacturesPaiementPartielAPIView(APIView):

    class Pagination(PageNumberPagination):
        page_size = 20
        page_size_query_param = "page_size"
        max_page_size = 100

    def get(self, request):
        try:
            from starlink_app.modules.starlink_facture.models import starlink_facture
            from starlink_app.modules.starlink_facture.serialisers import J_starlink_factureSerializer

            # Queryset de base avec filtres métier
            qs = starlink_facture.objects.filter(
                statut_id__in=[2, 3],
                montant_payer__isnull=False,
                montant__isnull=False,
            ).filter(
                montant_payer__lt=F('montant')
            )

            # Filtres optionnels
            client_id = request.GET.get('client_id')
            echeance_id = request.GET.get('echeance_id')
            type_facture_id = request.GET.get('type_facture_id')
            abonnement_id = request.GET.get('abonnement_id')

            filtre = Q()
            if client_id:
                filtre &= Q(client_id=client_id)
            if echeance_id:
                filtre &= Q(echeance_id=echeance_id)
            if type_facture_id:
                filtre &= Q(type_facture_id=type_facture_id)
            if abonnement_id:
                filtre &= Q(abonnement_id=abonnement_id)

            qs = qs.filter(filtre)

            # Gestion des expands
            expand_param = request.GET.get('expand', '')
            expands = []
            if expand_param:
                expands = [e.strip() for e in expand_param.split(',') if e.strip()]
                # Convertir les expands en select_related
                orm_paths = [e.replace('.', '__') for e in expands]
                if orm_paths:
                    qs = qs.select_related(*orm_paths)
            else:
                # Expands par défaut
                qs = qs.select_related('client_id', 'statut_id', 'type_facture_id', 'echeance_id', 'abonnement_id')
                expands = ['client_id', 'statut_id', 'type_facture_id', 'echeance_id', 'abonnement_id']

            qs = qs.order_by('-date_insertion')

            # Pagination
            paginator = self.Pagination()
            page = paginator.paginate_queryset(qs, request)

            serializer = J_starlink_factureSerializer(
                page,
                many=True,
                context={'request': request},
                expand=expands
            )

            return paginator.get_paginated_response(serializer.data)

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class StarlinkDashboardStatAPIView(APIView):

    def get(self, request):
        echeance_id = request.GET.get("echeance_id")
        annee       = request.GET.get("annee")
        client_id   = request.GET.get("client_id")

        # ------------------------------------------------------------------
        # FILTRES COMMUNS POUR LES PAIEMENTS VALIDÉS
        # ------------------------------------------------------------------
        filtres_paiement = Q(statut_validation_paiement_id=1)
        if echeance_id:
            filtres_paiement &= Q(echeance_id=echeance_id)
        if annee:
            filtres_paiement &= Q(date_insertion__year=annee)
        if client_id:
            filtres_paiement &= Q(client_id=client_id)

        # ------------------------------------------------------------------
        # 1️⃣ STATISTIQUES KITS — uniquement kits ACTIFS (statut=1)
        # ------------------------------------------------------------------
        kits_qs = StarlinkClientKitAbonnement.objects.filter(
            statut=1  # kits actifs uniquement
        ).select_related("type_abonnement")

        if client_id:
            kits_qs = kits_qs.filter(client_id=client_id)

        kits_total = kits_qs.aggregate(
            total_kits=Count("id"),
            total_prix_bif=Coalesce(Sum("type_abonnement__prix_bif"), 0.0)
        )

        # ------------------------------------------------------------------
        # 2️⃣ PAIEMENTS PAYÉS (DISTINCT CLIENT KIT)
        # ------------------------------------------------------------------
        kits_payes_ids = starlink_abonnement_paiement.objects.filter(
            filtres_paiement
        ).values_list("client_kit_abonnement_id", flat=True).distinct()

        paiements_total = kits_qs.filter(id__in=kits_payes_ids).aggregate(
            total_paiements=Count("id"),
            total_prix_bif=Coalesce(Sum("type_abonnement__prix_bif"), 0.0)
        )

        # ------------------------------------------------------------------
        # 3️⃣ NON PAYÉS — kits actifs qui n'ont pas de paiement validé
        # ------------------------------------------------------------------
        non_payes = kits_qs.exclude(id__in=kits_payes_ids).aggregate(
            total_non_payes=Count("id"),
            total_prix_bif_non_payes=Coalesce(Sum("type_abonnement__prix_bif"), 0.0)
        )

        # ------------------------------------------------------------------
        # RESPONSE FINAL
        # ------------------------------------------------------------------
        return Response({
            "kits_statistiques": {
                "total_kits": kits_total["total_kits"],
                "total_prix_bif": kits_total["total_prix_bif"],
            },
            "paiements_statistiques": {
                "total_paiements": paiements_total["total_paiements"],
                "total_prix_bif": paiements_total["total_prix_bif"],
                "no_payer": non_payes
            }
        })

class NonPayesListAPIView(APIView):
    class Pagination(PageNumberPagination):
        page_size = 20
        page_size_query_param = "page_size"
        max_page_size = 100

    def get(self, request):
        echeance_id = request.GET.get("echeance_id")
        annee       = request.GET.get("annee")
        client_id   = request.GET.get("client_id")
        type_abonnement = request.GET.get("type_abonnement")
        # statut kit : par défaut on prend uniquement les kits actifs (1)
        statut_kit  = request.GET.get("statut", 1)

        # Paiements déjà validés (statut_validation_paiement_id=1)
        filtres_paiement = Q(statut_validation_paiement_id=1)
        if echeance_id:
            filtres_paiement &= Q(echeance_id=echeance_id)
        if annee:
            filtres_paiement &= Q(date_insertion__year=annee)

        # IDs des kits déjà payés
        kits_payes_ids = starlink_abonnement_paiement.objects.filter(
            filtres_paiement
        ).values_list("client_kit_abonnement_id", flat=True).distinct()

        # Kits non payés — uniquement les kits actifs (statut=1 par défaut)
        non_payes_qs = StarlinkClientKitAbonnement.objects.exclude(
            id__in=kits_payes_ids
        ).filter(
            statut=statut_kit  # ← filtre sur les kits actifs
        ).select_related(
            "type_abonnement",
            "type_kit",
            "client_id",
            "client_id__type_client",
            "client_id__nature_client_id",
            "gestionnaire_id",
        )

        filtre_ = Q()
        if client_id:
            filtre_ &= Q(client_id=client_id)
        if type_abonnement:
            filtre_ &= Q(type_abonnement=type_abonnement)

        np_qs = non_payes_qs.filter(filtre_).order_by("id")

        # Gestion des expands
        expand_param = request.GET.get('expand', '')
        expands = [e.strip() for e in expand_param.split(',') if e.strip()] if expand_param else [
            'type_kit', 'type_abonnement', 'client_id', 'gestionnaire_id'
        ]

        paginator = self.Pagination()
        page = paginator.paginate_queryset(np_qs, request)

        serializer = StarlinkClientKitAbonnementSerializer(
            page,
            many=True,
            context={"request": request},
            expand=expands
        )

        return paginator.get_paginated_response(serializer.data)
