from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

from .models import entrepots
from .serializers import EntrepotSerializer


class EntrepotAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = entrepots.objects.all().order_by("entrepot_id")
    serializer_class = EntrepotSerializer
    pagination_class = CustomPagination

    permit_list_expands = [
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id'
    ]
    filterset_fields = (
        "province_id",
        "commune_id",
        "zone_id",
        "colline_id",
        "responsable",
        "statut",
    )
    search_fields = ("nom", "adresse", "telephone", "email")
    ordering_fields = (
        "entrepot_id",
        "nom",
        "province_id",
        "commune_id",
        "zone_id",
        "colline_id",
        "responsable",
        "statut",
        "created_at",
    )
