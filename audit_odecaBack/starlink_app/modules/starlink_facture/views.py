from .serialisers import *
from .models import starlink_facture
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework import serializers, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import APIException
from django.db import transaction
from .filters import starlink_factureFilter
from gestionUtilisateur.utils import DynamicExpandMixin
from starlink_app.services.ebms_client import EBMSClient, EBMSError
from starlink_app.services.ebms_client import send_starlink_invoice_to_ebms


class OBRIntegrationError(APIException):
    """Levée quand l'intégration OBR échoue à la création d'une facture."""
    status_code = status.HTTP_502_BAD_GATEWAY
    default_detail = "L'intégration de la facture auprès de l'OBR a échoué. La facture n'a pas été créée."
    default_code = "obr_integration_failed"


class starlink_factureAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_facture.objects.all().order_by("-date_insertion")
    serializer_class_read = J_starlink_factureSerializer
    serializer_class_write = I_starlink_factureSerializer
    filterset_class = starlink_factureFilter
    permit_list_expands = [
        "client_id",
        "abonnement_id",
        "statut_id",
        "type_facture_id",
        "echeance_id",
        "site_id",
        # Expands pour les champs imbriqués
        "kits",
        "kits.kit",
        "extensions",
        "extensions.materiel",
        "accessoires",
        "autres_frais",
        "autres_frais.autre_frais",
        "abonnements",
        "abonnements.abonnement",
        # Expands imbriqués pour abonnement_id
        "abonnement_id.type_kit",
        "abonnement_id.type_abonnement",
        "abonnement_id.gestionnaire_id",
        "abonnement_id.client_id",
        # Expands imbriqués pour abonnement_id.client_id (si besoin)
        "abonnement_id.client_id.type_client",
        # Expands imbriqués pour gestionnaire_id dans abonnement
        "abonnement_id.gestionnaire_id.type_gestionnaire",
    ]
    search_fields = ["num_facture"]

    def get_serializer_class(self):
        """Retourner le serializer approprié selon l'action"""
        if self.action == 'create_complete':
            return StarlinkFactureCreateSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            if self.action == 'create':
                return StarlinkFactureCreateSerializer
            return I_starlink_factureSerializer
        else:
            return J_starlink_factureSerializer

    def _send_to_obr(self, facture):
        """
        Envoie la facture à l'OBR. Ne catch plus EBMSError : l'appelant est
        responsable de faire rollback (via transaction.atomic) et de retourner
        une erreur au client si l'intégration échoue.
        """
        if facture.is_integre_obr:
            return

        try:
            reponse_obr = send_starlink_invoice_to_ebms(facture)
        except EBMSError as exc:
            # On laisse remonter : le bloc atomic() englobant annule la création
            # de la facture (et des kits/abonnements/etc. liés).
            raise OBRIntegrationError(detail=str(exc)) from exc

        facture.is_integre_obr = True

        # Si send_starlink_invoice_to_ebms renvoie l'identifiant attribué par
        # l'OBR, on le persiste. Adapter selon la forme réelle du retour
        # (dict, objet, etc.) une fois ebms_client.py sous les yeux.
        invoice_identifier = None
        if isinstance(reponse_obr, dict):
            invoice_identifier = reponse_obr.get("invoice_identifier") or reponse_obr.get("identifier")
        elif reponse_obr is not None:
            invoice_identifier = getattr(reponse_obr, "invoice_identifier", None)

        update_fields = ["is_integre_obr"]
        if invoice_identifier:
            facture.invoice_identifier = invoice_identifier
            update_fields.append("invoice_identifier")

        facture.save(update_fields=update_fields)

    @transaction.atomic
    def perform_create(self, serializer):
        facture = serializer.save()
        # Si _send_to_obr lève OBRIntegrationError, @transaction.atomic annule
        # tout (facture + lignes liées créées dans le serializer).
        self._send_to_obr(facture)

    @action(detail=False, methods=["post"], url_path="create-complete")
    @transaction.atomic
    def create_complete(self, request):
        """
        Créer une facture complète avec insertion automatique dans les tables liées
        (kits, abonnements, accessoires, autres_frais, extensions).
        Si l'intégration OBR échoue, toute la transaction est annulée et une
        erreur 502 est retournée : aucune facture partielle ne reste en base.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        facture = serializer.save()
        self._send_to_obr(facture)

        # Retourner les données complètes de la facture créée
        return Response(
            J_starlink_factureSerializer(facture).data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=False, methods=["get", "post"], url_path="verifier-obr")
    def verifier_facture_obr(self, request):
        invoice_identifier = request.data.get(
            "invoice_identifier",
            request.query_params.get("invoice_identifier"),
        )
        if not invoice_identifier or not str(invoice_identifier).strip():
            raise serializers.ValidationError({
                "invoice_identifier": "Ce champ est obligatoire."
            })

        try:
            response = EBMSClient().get_invoice(str(invoice_identifier).strip())
        except EBMSError as exc:
            return Response(
                {
                    "error": "La vérification de la facture auprès de l'OBR a échoué.",
                    "details": str(exc),
                },
                status=status.HTTP_502_BAD_GATEWAY,
            )

        return Response(response, status=status.HTTP_200_OK)