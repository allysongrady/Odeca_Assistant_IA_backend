from .serialisers import *
from .models import starlink_facture
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework import serializers, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .filters import starlink_factureFilter
from gestionUtilisateur.utils import DynamicExpandMixin
from starlink_app.services.ebms_client import EBMSClient, EBMSError
from starlink_app.services.ebms_client import send_starlink_invoice_to_ebms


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
        if facture.is_integre_obr:
            return
        try:
            send_starlink_invoice_to_ebms(facture)
            facture.is_integre_obr = True
            facture.save(update_fields=["is_integre_obr"])
        except EBMSError:
            # La facture reste disponible pour une nouvelle tentative OBR.
            return

    def perform_create(self, serializer):
        facture = serializer.save()
        self._send_to_obr(facture)

    @action(detail=False, methods=["post"], url_path="create-complete")
    def create_complete(self, request):
        """
        Créer une facture complète avec insertion automatique dans les tables liées
        (kits, abonnements, accessoires, autres_frais, extensions)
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
