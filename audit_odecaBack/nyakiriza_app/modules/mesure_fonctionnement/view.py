from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import MesureFonctionnement
from .serialize import MesureFonctionnementSerializer
from .filter import MesureFonctionnementFilter

class MesureFonctionnementAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = MesureFonctionnement.objects.select_related("fiche_id").all()
    serializer_class = MesureFonctionnementSerializer
    filterset_class = MesureFonctionnementFilter
    filterset_fields = ["fiche_id"]
    permit_list_expands = ["fiche_id"]