from .serialisers import (
    J_fournisseurSerializer,
    I_fournisseurSerializer,
)
from .models import fournisseur
# from .filters import fournisseurFilter

from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin


class fournisseurAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = fournisseur.objects.all().order_by("id")
    serializer_class_read = J_fournisseurSerializer
    serializer_class_write = I_fournisseurSerializer

    filterset_fields = (
        "pays_id",
        "devise_id"
    )

    permit_list_expands = [
        'pays_id',
        'devise_id',
    ]

    search_fields = [
        "raison_sociale",
        "nom_commercial",
        "personne_contact",
        "fonction_contact",
        "telephone",
        "email",
        "ville",
        "numero_rc",
        "numero_nif",
        "mode_paiement",
    ]