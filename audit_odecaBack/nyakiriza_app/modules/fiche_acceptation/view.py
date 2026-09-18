from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import FicheAcceptationFilter
from .models import FicheAcceptation
from .serialize import FicheAcceptationSerializer


class FicheAcceptationAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = (
        FicheAcceptation.objects.select_related(
            "installation_id",
            "installation_id__site_reference_id",
            "installation_id__site_reference_id__site_id",
        )
        .all()
        .order_by("-date_collecte")
    )
    serializer_class = FicheAcceptationSerializer
    filterset_class = FicheAcceptationFilter
    filterset_fields = ["statut", "decision_acceptation", "installation_id"]
    permit_list_expands = [
        "installation_id",
        "installation_id.site_reference_id",
        "installation_id.site_reference_id.site_id",
    ]