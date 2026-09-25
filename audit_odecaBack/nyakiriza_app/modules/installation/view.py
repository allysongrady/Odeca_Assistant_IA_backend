from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import InstallationFilter
from .models import Installation
from .serialize import InstallationSerializer


class InstallationAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = (
        Installation.objects.select_related(
            "site_reference_id", "site_reference_id__site_id"
        )
        .all()
        .order_by("-date_installation")
    )
    serializer_class = InstallationSerializer
    filterset_class = InstallationFilter
    filterset_fields = ["site_reference_id", "numero_kit", "actif"]
    permit_list_expands = [
        "installation_id",
        "site_reference_id",
        "site_reference_id.site_id",
    ]