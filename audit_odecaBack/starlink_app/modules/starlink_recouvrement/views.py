from rest_framework.decorators import action
from django.db import transaction
from django_filters.rest_framework import DjangoFilterBackend
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import OrderingFilter, SearchFilter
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

        data_paiement = {

            "recouvrement_id": recouvrement.id,

            "client_id": recouvrement.client_id,

            "montant": montant,

            "commentaire": request.data.get(
                "commentaire"
            ),

            "user_id": request.data.get(
                "user_id"
            ),

            # Source définie par ton besoin
            "source": 2,

            "num_facture": request.data.get(
                "num_facture"
            ),

            "facture_id": request.data.get(
                "facture_id"
            ),

            "type_abonnement_id": request.data.get(
                "type_abonnement_id"
            ),

            "client_kit_abonnement_id": request.data.get(
                "client_kit_abonnement_id"
            ),

            "echeance_id": request.data.get(
                "echeance_id"
            ),

            "code_client": request.data.get(
                "code_client"
            ),

            "path": request.data.get(
                "path"
            ),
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