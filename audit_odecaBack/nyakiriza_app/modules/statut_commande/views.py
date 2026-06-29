from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet

from .models import StatutCommande
from .serialisers import StatutCommandeSerializer


class StatutCommandeAPIView(FlexFieldsModelViewSet):
    queryset = StatutCommande.objects.all().order_by("statut_commande_id")
    serializer_class = StatutCommandeSerializer
    pagination_class = CustomPagination
    search_fields = ("description",)
    ordering_fields = ("statut_commande_id", "description")
