from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet

from .models import MouvementStock
from .serialisers import MouvementStockSerializer


class MouvementStockAPIView(FlexFieldsModelViewSet):
    queryset = (
        MouvementStock.objects.select_related("equipement_id", "commande_id")
        .all()
        .order_by("-date_mouvement")
    )
    serializer_class = MouvementStockSerializer
    pagination_class = CustomPagination
    filterset_fields = (
        "equipement_id",
        "commande_id",
        "type_mouvement_id",
        "utilisateur_id",
    )
    search_fields = ("observation",)
    ordering_fields = (
        "mouvement_stock_id",
        "equipement_id",
        "commande_id",
        "type_mouvement_id",
        "quantite",
        "stock_avant",
        "quantite_ajoute",
        "stock_apres",
        "date_mouvement",
        "utilisateur_id",
    )
