from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import FicheInstallateur
from .serialize import FicheInstallateurSerializer
from .filter import FicheInstallateurFilter

class FicheInstallateurAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = FicheInstallateur.objects.select_related("fiche_id", "installateur_id").all()
    serializer_class = FicheInstallateurSerializer
    filterset_class = FicheInstallateurFilter
    filterset_fields = ["fiche_id", "installateur_id", "est_principal"]
    permit_list_expands = ["fiche_id", "installateur_id"]