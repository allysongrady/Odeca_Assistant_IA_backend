from cafe_app.utils import CustomPagination
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet

from .models import StarlinkConversionProspect
from .serialisers import InsertStarlinkConversionProspectSerializer


class StarlinkConversionProspectAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    permit_list_expands = ["client_id", "user_id"]
    queryset = StarlinkConversionProspect.objects.all().order_by("-id")
    serializer_class = InsertStarlinkConversionProspectSerializer
    pagination_class = CustomPagination
    filterset_fields = ("client_id", "user_id", "type_justificatif")
    search_fields = ("numero_justificatif", "fichier_justificatif", "commentaire")
    ordering_fields = (
        "id",
        "client_id",
        "user_id",
        "date_conversion",
        "type_justificatif",
        "created_at",
    )
