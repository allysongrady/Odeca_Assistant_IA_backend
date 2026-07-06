from .serialisers import (
    J_CommandeSerializer,
    I_CommandeSerializer,
)
from .models import Commande

from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from cafe_app.utils import CustomPagination


class CommandeAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = Commande.objects.select_related(
        "statut_commande_id", "fournisseur_id", "type_equipement_id"
    ).all().order_by("-created_at")
    serializer_class_read = J_CommandeSerializer
    serializer_class_write = I_CommandeSerializer
    pagination_class = CustomPagination

    filterset_fields = [
        'fournisseur_id',
        'statut_commande_id',
        'type_equipement_id',
        'date_commande',
        'date_livraison_prevue',
        'fournisseur_id__pays_id',
        'fournisseur_id__devise_id',
    ]

    permit_list_expands = [
        "fournisseur_id",
        "statut_commande_id",
        "type_equipement_id",
        "fournisseur_id.pays_id",
        "fournisseur_id.devise_id",
    ]

    search_fields = [
        'reference',
        'observation',
        'fournisseur_id__raison_sociale',
        'fournisseur_id__nom_commercial',
        'fournisseur_id__telephone',
        'fournisseur_id__email'
    ]

    ordering_fields = [
        "commande_id",
        "reference",
        "fournisseur_id",
        "type_equipement_id",
        "date_commande",
        "date_livraison_prevue",
        "statut_commande_id",
        "created_at",
        "updated_at",
    ]
