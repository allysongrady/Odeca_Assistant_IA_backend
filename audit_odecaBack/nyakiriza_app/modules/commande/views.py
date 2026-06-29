from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet

from .models import Commande
from .serialisers import CommandeSerializer


class CommandeAPIView(FlexFieldsModelViewSet):
    queryset = Commande.objects.select_related("statut_commande_id").all().order_by("-created_at")
    serializer_class = CommandeSerializer
    pagination_class = CustomPagination
    filterset_fields = (
        "fournisseur_id",
        "statut_commande_id",
        "date_commande",
        "date_livraison_prevue",
    )
    search_fields = ("reference", "piece_jointe", "observation")
    ordering_fields = (
        "commande_id",
        "reference",
        "fournisseur_id",
        "date_commande",
        "date_livraison_prevue",
        "statut_commande_id",
        "created_at",
        "updated_at",
    )
