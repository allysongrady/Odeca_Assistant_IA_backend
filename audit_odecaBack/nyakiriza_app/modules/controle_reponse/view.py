from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import ControleReponseFilter
from .models import ControleReponse
from .serialize import ControleReponseSerializer


class ControleReponseAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = ControleReponse.objects.select_related("fiche_id", "controle_id").all()
    serializer_class = ControleReponseSerializer
    filterset_class = ControleReponseFilter
    filterset_fields = ["fiche_id", "controle_id", "resultat", "corrige"]
    permit_list_expands = ["fiche_id", "controle_id"]