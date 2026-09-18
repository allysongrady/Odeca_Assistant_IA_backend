import uuid
from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import SiteReferenceFilter
from .models import SiteReference
from .serialize import SiteReferenceSerializer


class SiteReferenceAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = (
        SiteReference.objects.select_related(
            "site_id", "site_id__commune_id"
        )
        .all()
        .order_by("nom_reference")
    )
    serializer_class = SiteReferenceSerializer
    filterset_class = SiteReferenceFilter
    filterset_fields = ["site_id", "phase", "entreprise", "actif"]
    permit_list_expands = ["site_id", "site_id.commune_id"]