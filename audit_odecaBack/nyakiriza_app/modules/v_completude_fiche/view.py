from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ReadOnlyModelViewSet
from .filter import VCompletudeFicheFilter
from .models import VCompletudeFiche
from .serialize import VCompletudeFicheSerializer


class VCompletudeFicheAPIView(DynamicExpandMixin, ReadOnlyModelViewSet):
    queryset = VCompletudeFiche.objects.all()
    serializer_class = VCompletudeFicheSerializer
    filterset_class = VCompletudeFicheFilter
    filterset_fields = ["fiche_id"]
    permit_list_expands = []