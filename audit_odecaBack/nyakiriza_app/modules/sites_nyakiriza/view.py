from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import SiteFilter
from .models import Site
from .serialize import SiteSerializer


class SiteAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = (
        Site.objects.select_related(
            "commune_id",
            "commune_id__district_id",
            "commune_id__district_id__province_id",
        )
        .all()
        .order_by("nom")
    )
    serializer_class = SiteSerializer
    filterset_class = SiteFilter
    filterset_fields = [
        "commune_id",
        "commune_id__district_id",
        "commune_id__district_id__province_id",
        "type_site",
        "actif",
    ]
    permit_list_expands = [
        "commune_id",
        "commune_id.district_id",
        "commune_id.district_id.province_id",
    ]