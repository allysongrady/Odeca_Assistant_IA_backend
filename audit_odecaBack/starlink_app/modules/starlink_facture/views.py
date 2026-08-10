from .serialisers import *
from .models import starlink_facture
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_factureFilter
from gestionUtilisateur.utils import DynamicExpandMixin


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
