from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ReadOnlyModelViewSet
from .filter import VFicheResumeFilter
from .models import VFicheResume
from .serialize import VFicheResumeSerializer


class VFicheResumeAPIView(DynamicExpandMixin, ReadOnlyModelViewSet):
    queryset = VFicheResume.objects.all().order_by("-date_collecte")
    serializer_class = VFicheResumeSerializer
    filterset_class = VFicheResumeFilter
    filterset_fields = ["statut", "decision_acceptation"]
    permit_list_expands = []