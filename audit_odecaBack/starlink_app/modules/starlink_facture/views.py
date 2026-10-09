from .serialisers import *
from .models import starlink_facture
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework import serializers, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.exceptions import APIException
from django.db import transaction
from django.forms.models import model_to_dict
from .filters import starlink_factureFilter
from gestionUtilisateur.utils import DynamicExpandMixin
from starlink_app.services.ebms_client import EBMSClient, EBMSError, generate_invoice_number
from starlink_app.services.ebms_client import send_starlink_invoice_to_ebms
from starlink_app.modules.starlink_facture_kit.models import starlink_facture_kit
from starlink_app.modules.starlink_facture_extension.models import starlink_facture_extension
from starlink_app.modules.starlink_facture_autre_frais.models import starlink_facture_autre_frais
from starlink_app.modules.starlink_facture_accessoire.models import starlink_facture_accessoire
from starlink_app.modules.starlink_facture_abonnement.models import starlink_facture_abonnement
from starlink_app.modules.starlink_proforma_client.models import starlink_proforma_client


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
        "proforma_client",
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

    @transaction.atomic
    def create(self, request, *args, **kwargs):
        """
        Override create pour utiliser J_starlink_factureSerializer en réponse.
        StarlinkFactureCreateSerializer est write-only : ses IntegerField FK
        ne peuvent pas sérialiser les instances Django en retour (TypeError).
        """
        serializer = StarlinkFactureCreateSerializer(
            data=request.data, context=self.get_serializer_context()
        )
        serializer.is_valid(raise_exception=True)
        facture = serializer.save()
        self._send_to_obr(facture)
        self._marquer_proforma_facturee(facture)
        return Response(
            J_starlink_factureSerializer(facture, context=self.get_serializer_context()).data,
            status=status.HTTP_201_CREATED,
        )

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

    def _marquer_proforma_facturee(self, facture):
        """
        Si la facture est liée à une proforma, passe celle-ci au statut Facturée (4).
        Ne lève pas d'exception si la proforma est absente ou déjà dans un autre statut :
        la création de la facture reste valide dans tous les cas.
        """
        if facture.proforma_client_id:
            starlink_proforma_client.objects.filter(
                id_proforma_client=facture.proforma_client_id
            ).update(statut_validation=starlink_proforma_client.STATUT_VALIDATION_FACTUREE)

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
        # Passer la proforma associée en statut "Facturée" (4)
        self._marquer_proforma_facturee(facture)

        # Retourner les données complètes de la facture créée
        return Response(
            J_starlink_factureSerializer(facture).data,
            status=status.HTTP_201_CREATED
        )

    @action(detail=True, methods=["post"], url_path="corriger-obr")
    @transaction.atomic
    def corriger_facture_obr(self, request, pk=None):
        """Annule la facture OBR précédente et recrée une version corrigée sans perdre la référence de vérification."""
        facture = self.get_object()
        updates = request.data.get("updates") or request.data.get("champs") or {}
        if not isinstance(updates, dict):
            raise serializers.ValidationError({"updates": "Le payload doit être un objet JSON."})

        ancienne_reference = (facture.invoice_identifier or "").strip()
        motif = request.data.get("motif") or "Correction de facture"

        if facture.is_integre_obr and ancienne_reference:
            try:
                EBMSClient().cancel_invoice(ancienne_reference, motif)
            except EBMSError as exc:
                raise serializers.ValidationError({
                    "obr": f"Annulation impossible chez l'OBR: {exc}"
                }) from exc

        facture_data = model_to_dict(
            facture,
            exclude=["id", "num_facture", "invoice_identifier", "is_integre_obr", "date_insertion"],
        )

        client_nom = ""
        if getattr(facture, "client_id", None) is not None:
            client_nom = getattr(facture.client_id, "nom", "")

        facture_data.update({
            "num_facture": generate_invoice_number(facture.id + 1, client_nom),
            "is_integre_obr": False,
            "invoice_identifier": None,
        })

        allowed_fields = {field.name for field in starlink_facture._meta.get_fields() if hasattr(field, "attname")}
        for key, value in updates.items():
            if key in allowed_fields:
                facture_data[key] = value

        corrected_facture = starlink_facture.objects.create(**facture_data)

        relation_models = (
            (starlink_facture_kit, "facture_id"),
            (starlink_facture_extension, "facture_id"),
            (starlink_facture_autre_frais, "facture_id"),
            (starlink_facture_accessoire, "facture_id"),
            (starlink_facture_abonnement, "facture_id"),
        )

        for model_class, related_field in relation_models:
            for row in model_class.objects.filter(**{related_field: facture}):
                row_values = {
                    field.name: getattr(row, field.name)
                    for field in row._meta.fields
                    if field.name != "id"
                    and field.name != related_field
                    and field.name not in {"id_facture_kit", "id_facture_abonnement"}
                }
                row_values[related_field] = corrected_facture
                model_class.objects.create(**row_values)

        if facture.is_integre_obr and ancienne_reference:
            try:
                obr_response = send_starlink_invoice_to_ebms(
                    corrected_facture,
                    cancelled_invoice_ref=ancienne_reference,
                )
            except EBMSError as exc:
                raise OBRIntegrationError(detail=str(exc)) from exc

            response_payload = obr_response.get("response", {}) if isinstance(obr_response, dict) else {}
            new_identifier = (
                response_payload.get("invoice_identifier")
                or response_payload.get("identifier")
                or response_payload.get("result", {}).get("invoice_identifier")
            )
            if new_identifier:
                corrected_facture.invoice_identifier = new_identifier
            corrected_facture.is_integre_obr = True
            corrected_facture.save(update_fields=["invoice_identifier", "is_integre_obr"])

        return Response(
            J_starlink_factureSerializer(corrected_facture).data,
            status=status.HTTP_201_CREATED,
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