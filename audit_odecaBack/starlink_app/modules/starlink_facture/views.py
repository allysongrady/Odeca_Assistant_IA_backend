from .serialisers import *
from .models import starlink_facture
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework import serializers, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .filters import starlink_factureFilter
from gestionUtilisateur.utils import DynamicExpandMixin
from starlink_app.services.ebms_client import EBMSClient, EBMSError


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
