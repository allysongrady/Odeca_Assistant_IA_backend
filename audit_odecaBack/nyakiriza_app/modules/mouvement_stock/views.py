from .serialisers import (
    J_MouvementStockSerializer,
    I_MouvementStockSerializer,
)
from .models import MouvementStock

from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from cafe_app.utils import CustomPagination


class MouvementStockAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MouvementStock.objects.select_related(
        "commande_id", "type_mouvement_id", "utilisateur_id"
    ).all().order_by("-date_mouvement")
    serializer_class_read = J_MouvementStockSerializer
    serializer_class_write = I_MouvementStockSerializer
    pagination_class = CustomPagination

    filterset_fields = [
        'commande_id',
        'type_mouvement_id',
        'utilisateur_id',
        'utilisateur_id__profil_id',
        'utilisateur_id__fonction_id',
    ]

    permit_list_expands = [
        "commande_id",
        "type_mouvement_id",
        "utilisateur_id",
        "utilisateur_id.profil_id",
        "utilisateur_id.fonction_id",
        "commande_id.fournisseur_id",
        "commande_id.statut_commande_id",
        "commande_id.type_equipement_id",
        "utilisateur_id.profil_id",
        "utilisateur_id.fonction_id", 
    ]

    search_fields = [
        'observation',
        'utilisateur_id__prenom',
        'utilisateur_id__telephone',
        'utilisateur_id__email_pro',
        'utilisateur_id__profil_id__profil_descr'
    ]

    ordering_fields = [
        "mouvement_stock_id",
        "commande_id",
        "type_mouvement_id",
        "stock_avant",
        "quantite_ajoute",
        "stock_apres",
        "date_mouvement",
        "utilisateur_id",
    ]
