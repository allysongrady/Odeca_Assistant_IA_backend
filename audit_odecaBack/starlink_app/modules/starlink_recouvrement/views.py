from django.utils import timezone

from rest_framework.decorators import action
from django.db import transaction
from django_filters.rest_framework import DjangoFilterBackend
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import OrderingFilter, SearchFilter

from other_modules.email_config import send_email_auto
# from starlink_app.modules.starlink.starlink_sdk.client import StarlinkClient
from starlink_app.modules.starlink_client.models import StarlinkClient
from .models import StarlinkRecouvrement
from .serialisers import InsertStarlinkRecouvrementSerializer, StarlinkRecouvrementSerializer
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.response import Response
from rest_framework import status
# from starlink_abonnement_paiement.serialisers import CreateStarlinkAbonnementPaiementSerializer
from starlink_app.modules.starlink_abonnement_paiement.serialisers import (
    CreateStarlinkAbonnementPaiementSerializer
)
from django.shortcuts import get_object_or_404

class StarlinkRecouvrementAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkRecouvrement.objects.all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = [
        'type_recouvrement_id',
        'client_id',
        'mois',
        'periode',
        'code',
        'date_paiement',
        'date_remboursement',
    ]
    search_fields = ['nom', 'mois', 'periode', 'code']
    ordering_fields = [
        'id',
        'nom',
        'mois',
        'periode',
        'montant_du',
        'montant_paye',
        'date_paiement',
        'montant_rembourse',
        'date_remboursement',
        'created_at',
    ]
    ordering = ['-created_at']
    permit_list_expands = ['type_recouvrement_id', 'client_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return StarlinkRecouvrementSerializer
        return InsertStarlinkRecouvrementSerializer

    # =========================================================
    # 9. ENREGISTRER UN PAIEMENT
    # =========================================================
    
    # POST /starlink-recouvrement/{id}/paiement/
    #
     
    @action(
        detail=False,
        methods=['post'],
        url_path=r'enregistrer_paiement/(?P<pk>[^/.]+)'
    )
    # ---------------------------------------------------------
    # 10. TRANSACTION
    # ---------------------------------------------------------
    @transaction.atomic
    def enregistrer_paiement(self, request, pk=None):

        # =========================================================
        # 1. RÉCUPÉRER LE RECOUVREMENT
        # =========================================================

        # recouvrement = self.get_object()
        recouvrement = get_object_or_404 (
            StarlinkRecouvrement,
            pk=pk
        )

        # =========================================================
        # 2. RÉCUPÉRER LE MONTANT
        # =========================================================

        montant = request.data.get('montant')

        if not montant:
            return Response(
                {
                    'error': 'Le montant du paiement est obligatoire.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # =========================================================
        # 3. CONVERSION DU MONTANT
        # =========================================================

        try:
            montant = float(montant)

        except (TypeError, ValueError):

            return Response(
                {
                    'error': 'Le montant du paiement est invalide.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        # =========================================================
        # 4. VÉRIFIER QUE LE MONTANT EST POSITIF
        # =========================================================

        if montant <= 0:

            return Response(
                {
                    'error': 'Le montant doit être supérieur à 0.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )


        # =========================================================
        # 5. RÉCUPÉRER LES MONTANTS DU RECOUVREMENT
        # =========================================================

        montant_du = float(
            recouvrement.montant_du or 0
        )

        montant_paye = float(
            recouvrement.montant_paye or 0
        )


        # =========================================================
        # 6. CALCULER LE SOLDE
        # =========================================================

        solde = montant_du - montant_paye


        # =========================================================
        # 8. PRÉPARER LES DONNÉES DU PAIEMENT
        # =========================================================
        client = recouvrement.client_id

        data_paiement = {

            "recouvrement_id": recouvrement.id,
            "client_id": recouvrement.client_id_id,
            # "code_client": recouvrement.client_id_id.code_client,
            # Récupéré directement dans starlink_client
            "code_client": client.code_new,
            "montant": montant,
            "commentaire": request.data.get(
                "commentaire"
            ),
            "user_id": request.data.get(
                "user_id"
            ),
            # Source définie par ton besoin
            "source": 2,
            "num_facture": request.data.get("num_facture"),
            "facture_id": request.data.get("facture_id"),
            # "type_abonnement_id": request.data.get("type_abonnement_id"),
            # "client_kit_abonnement_id": request.data.get("client_kit_abonnement_id"),
            "echeance_id": request.data.get("cycle"),
            "path": request.data.get("path"),
        }


        # =========================================================
        # 9. CRÉER LE PAIEMENT AVEC LE SERIALIZER
        # =========================================================

        serializer_paiement = (
            CreateStarlinkAbonnementPaiementSerializer (
                data=data_paiement
            )
        )

        serializer_paiement.is_valid(
            raise_exception=True
        )

        paiement = serializer_paiement.save()


        # =========================================================
        # 10. CALCULER LE NOUVEAU MONTANT PAYÉ
        # =========================================================

        nouveau_montant_paye = (
            montant_paye + montant
        )


        # =========================================================
        # 11. CALCULER LE NOUVEAU SOLDE
        # =========================================================

        nouveau_solde = (
            montant_du - nouveau_montant_paye
        )


        # =========================================================
        # 12. PRÉPARER LA MISE À JOUR DU RECOUVREMENT
        # =========================================================

        data_recouvrement = {

            "montant_paye": nouveau_montant_paye,

            "date_paiement": request.data.get(
                "date_paiement"
            ),
        }


        # =========================================================
        # 13. METTRE À JOUR LE RECOUVREMENT AVEC SON SERIALIZER
        # =========================================================

        serializer_recouvrement = (
            InsertStarlinkRecouvrementSerializer(
                recouvrement,
                data=data_recouvrement,
                partial=True
            )
        )

        serializer_recouvrement.is_valid(
            raise_exception=True
        )

        recouvrement = serializer_recouvrement.save()


        # =========================================================
        # 14. RETOURNER LA RÉPONSE
        # =========================================================

        return Response(
            {
                "success": True,

                "message": (
                    "Paiement enregistré "
                    "avec succès"
                ),

                "paiement_id": paiement.id,

                "recouvrement_id": recouvrement.id,

                "montant_du": montant_du,

                "montant_paye": nouveau_montant_paye,

                "solde": nouveau_solde,
            },

            status=status.HTTP_201_CREATED
        )

    @action(
        detail=False,
        methods=['post'],
        url_path='envoyer_mail'
    )
    def envoyer_mail(self, request):

        # =========================================================
        # 1. RÉCUPÉRER LES DONNÉES DU FRONT
        # =========================================================

        client_id = request.data.get("client_id")
        objet = request.data.get("objet")
        contenu = request.data.get("contenu")

        # =========================================================
        # 2. VALIDATION
        # =========================================================

        if not client_id:
            return Response(
                {
                    "success": False,
                    "error": "client_id est obligatoire."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if not objet:
            return Response(
                {
                    "success": False,
                    "error": "L'objet du mail est obligatoire."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if not contenu:
            return Response(
                {
                    "success": False,
                    "error": "Le contenu du mail est obligatoire."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # =========================================================
        # 3. RÉCUPÉRER LE CLIENT
        # =========================================================

        client = get_object_or_404(
            StarlinkClient,
            pk=client_id
        )

        # =========================================================
        # 4. RÉCUPÉRER L'EMAIL DU CLIENT
        # =========================================================

        # client_email = client.email
        client_email = "christa@mediabox.bi"

        if not client_email:
            return Response(
                {
                    "success": False,
                    "error": "Aucune adresse email n'est renseignée pour ce client."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # =========================================================
        # 5. EMAILS EN COPIE
        # =========================================================

        email_copie = [
            # "starlink_client_support@mediabox.bi",
            # "alexis@mediabox.bi",
            "christahatungimana21@gmail.com"
        ]

        # =========================================================
        # 6. PRÉPARER LE CONTEXTE
        # =========================================================

        context = {
            "SUBJECT": objet,
            "EMAIL": client_email,
            "CC": email_copie,
            "CONTENU": contenu,
            "PRENOM_CLIENT": client.nom if client.nom else "Client",
            "EMAIL_CLIENT": "",
            "TEMPLATE": "starlink_recouvrement_notifier_client.html",
            "YEAR": timezone.now().year,
        }

        # =========================================================
        # 7. ENVOYER LE MAIL
        # =========================================================

        try:

            success, result = send_email_auto(context)

            if not success:
                return Response(
                    {
                        "success": False,
                        "error": f"Erreur lors de l'envoi du mail : {result}"
                    },
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

        except Exception as e:

            return Response(
                {
                    "success": False,
                    "error": f"Erreur lors de l'envoi du mail : {str(e)}"
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

        # =========================================================
        # 8. RÉPONSE
        # =========================================================

        return Response(
            {
                "success": True,
                "message": "Mail envoyé avec succès.",
                "client_id": client.id,
                "email": client_email,
                "cc": email_copie,
            },
            status=status.HTTP_200_OK
        )
        

from decimal import Decimal

from django.db.models import F, Q
from django.utils import timezone
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import StarlinkRecouvrement,StarlinkRecouvrementHistorique  


# @api_view(['GET'])
# def cron_fonction_recouvrement(request):
#     """
#     Relance par email les clients ayant des impayés (montant_du > montant_paye)
#     dans starlink_recouvrement, en utilisant le template
#     'notification_starlink_recouvrement.html' via send_email_auto.

#     A appeler via un cron HTTP (ex: curl, cron-job.org, etc.).
#     """

#     impayes = (
#         StarlinkRecouvrement.objects
#         .select_related('client_id', 'type_recouvrement_id')
#         .filter(montant_du__isnull=False)
#         .filter(Q(montant_paye__isnull=True) | Q(montant_paye__lt=F('montant_du')))
#         .exclude(client_id__isnull=True)
#     )

#     total_envoyes = 0
#     total_erreurs = 0
#     total_ignores = 0

#     for reponse in impayes:
#         client = reponse.client_id

#         email = getattr(client, 'email', None)  # ADAPTER si le champ s'appelle autrement
#         nom_client = getattr(client, 'nom', None)
#         code_client = getattr(client, 'code_new', None)   # ADAPTER

#         if not email:
#             total_ignores += 1
#             continue

#         montant_du = reponse.montant_du or Decimal('0')
#         montant_paye = reponse.montant_paye or Decimal('0')
#         reste = montant_du - montant_paye

#         type_libelle = (
#             reponse.type_recouvrement_id.libelle
#             if getattr(reponse.type_recouvrement_id, 'libelle', None)
#             else (str(reponse.type_recouvrement_id) if reponse.type_recouvrement_id else 'N/A')
#         )

#         object_email = f"{code_client} - Relance de paiement"

#         context = {
#             'SUBJECT': object_email,
#             'EMAIL': email,
#             'CC': [],
#             'CONTACT': "(+257) 76 126 000",
#             'CODE_CLIENT': code_client,
#             'NOM_CLIENT': nom_client,
#             'PERIODE': reponse.periode or 'N/A',
#             'TYPE_RECOUVREMENT': type_libelle,
#             'MONTANT_DU': montant_du,
#             'MONTANT_PAYE': montant_paye,
#             'MONTANT': reste,
#             'TEMPLATE': 'notification_starlink_recouvrement.html',
#             'ATTACHMENT': None,
#             'YEAR': timezone.now().year,
#         }

#         try:
#             send_email_auto(context)
#             total_envoyes += 1
#         except Exception as e:
#             total_erreurs += 1
#             print(f"[ERREUR EMAIL] {code_client} : {e}")

#     return Response({
#         "clients_notifies": total_envoyes,
#         "erreurs": total_erreurs,
#         "clients_sans_email": total_ignores,
#     })
    


@api_view(['GET'])
def cron_fonction_recouvrement(request):
    """
    Relance par email les clients ayant des impayés (montant_du > montant_paye)
    dans starlink_recouvrement, en utilisant le template
    'notification_starlink_recouvrement.html' via send_email_auto.
    Enregistre également un historique de chaque relance envoyée.

    A appeler via un cron HTTP (ex: curl, cron-job.org, etc.).
    """

    impayes = (
        StarlinkRecouvrement.objects
        .select_related('client_id', 'type_recouvrement_id')
        .filter(montant_du__isnull=False)
        .filter(Q(montant_paye__isnull=True) | Q(montant_paye__lt=F('montant_du')))
        .exclude(client_id__isnull=True)
    )

    total_envoyes = 0
    total_erreurs = 0
    total_ignores = 0

    for reponse in impayes:
        client = reponse.client_id

        email = getattr(client, 'email', None)  # ADAPTER si le champ s'appelle autrement
        nom_client = getattr(client, 'nom', None)
        code_client = getattr(client, 'code_new', None)   # ADAPTER

        if not email:
            total_ignores += 1
            continue

        montant_du = reponse.montant_du or Decimal('0')
        montant_paye = reponse.montant_paye or Decimal('0')
        reste = montant_du - montant_paye

        type_libelle = (
            reponse.type_recouvrement_id.libelle
            if getattr(reponse.type_recouvrement_id, 'libelle', None)
            else (str(reponse.type_recouvrement_id) if reponse.type_recouvrement_id else 'N/A')
        )

        object_email = f"{code_client} - Relance de paiement"

        contenu = (
            f"Bonjour {nom_client},\n"
            f"Nous vous informons que le montant de {reste} FBU relatif à la période "
            f"{reponse.periode or 'N/A'} n'a pas encore été réglé à ce jour.\n"
            f"Nous vous prions de bien vouloir procéder au paiement dans les meilleurs délais.\n"
            f"Nous restons à votre disposition pour toute information complémentaire.\n"
            f"Cordialement,"
        )

        context = {
            'SUBJECT': object_email,
            'EMAIL': email,
            'CC': [],
            'CONTACT': "(+257) 76 126 000",
            'CODE_CLIENT': code_client,
            'NOM_CLIENT': nom_client,
            'PERIODE': reponse.periode or 'N/A',
            'TYPE_RECOUVREMENT': type_libelle,
            'MONTANT_DU': montant_du,
            'MONTANT_PAYE': montant_paye,
            'MONTANT': reste,
            'TEMPLATE': 'notification_starlink_recouvrement.html',
            'ATTACHMENT': None,
            'YEAR': timezone.now().year,
        }

        try:
            send_email_auto(context)
            total_envoyes += 1

            StarlinkRecouvrementHistorique.objects.create(
                id_recouvrement=reponse,
                contenu=contenu,
                montant_restant=reste,
            )
        except Exception as e:
            total_erreurs += 1
            print(f"[ERREUR EMAIL] {code_client} : {e}")

    return Response({
        "clients_notifies": total_envoyes,
        "erreurs": total_erreurs,
        "clients_sans_email": total_ignores,
    })       

from django.db.models import Q
from rest_framework import serializers
from rest_framework.pagination import PageNumberPagination



class CustomPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'


class StarlinkRecouvrementHistoriqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = StarlinkRecouvrementHistorique
        fields = ['id', 'id_recouvrement', 'contenu', 'montant_restant', 'date_insertion']


@api_view(['GET'])
def get_starlink_recouvrement_historique(request):
    """
    Liste l'historique des recouvrements avec filtres, recherche et pagination.

    Query params supportés :
        - search           : recherche texte dans 'contenu'
        - id_recouvrement  : filtre exact sur l'id du recouvrement
        - montant_min      : montant_restant >= valeur
        - montant_max      : montant_restant <= valeur
        - date_debut       : date_insertion >= valeur (format YYYY-MM-DD)
        - date_fin         : date_insertion <= valeur (format YYYY-MM-DD)
        - ordering         : champ de tri (ex: 'date_insertion' ou '-date_insertion')
        - page             : numéro de page
        - page_size        : taille de page (défaut 10)
    """

    queryset = StarlinkRecouvrementHistorique.objects.all()

    # --- Recherche texte ---
    search = request.query_params.get('search')
    if search:
        queryset = queryset.filter(contenu__icontains=search)

    # --- Filtre par id_recouvrement ---
    id_recouvrement = request.query_params.get('id_recouvrement')
    if id_recouvrement:
        queryset = queryset.filter(id_recouvrement=id_recouvrement)

    # --- Filtre par montant_restant (min / max) ---
    montant_min = request.query_params.get('montant_min')
    if montant_min:
        queryset = queryset.filter(montant_restant__gte=montant_min)

    montant_max = request.query_params.get('montant_max')
    if montant_max:
        queryset = queryset.filter(montant_restant__lte=montant_max)

    # --- Filtre par date_insertion (plage) ---
    date_debut = request.query_params.get('date_debut')
    if date_debut:
        queryset = queryset.filter(date_insertion__date__gte=date_debut)

    date_fin = request.query_params.get('date_fin')
    if date_fin:
        queryset = queryset.filter(date_insertion__date__lte=date_fin)

    # --- Tri ---
    ordering = request.query_params.get('ordering', '-date_insertion')
    champs_autorises = ['date_insertion', '-date_insertion', 'montant_restant', '-montant_restant', 'id', '-id']
    if ordering in champs_autorises:
        queryset = queryset.order_by(ordering)
    else:
        queryset = queryset.order_by('-date_insertion')

    # --- Pagination ---
    paginator = CustomPagination()
    page = paginator.paginate_queryset(queryset, request)
    serializer = StarlinkRecouvrementHistoriqueSerializer(page, many=True)

    return paginator.get_paginated_response(serializer.data)