from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from .models import devises
from .serialisers import DeviseSerializer


class DeviseAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = devises.objects.all().order_by("description")
    serializer_class = DeviseSerializer
    pagination_class = CustomPagination

    filterset_fields = (
        "description",
    )

    search_fields = (
        "description",
    )

    ordering_fields = (
        "id",
        "description",
    )