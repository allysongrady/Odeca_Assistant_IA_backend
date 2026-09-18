from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import ControleCatalogue
from .serialize import ControleCatalogueSerializer
from .filter import ControleCatalogueFilter

class ControleCatalogueAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = ControleCatalogue.objects.all().order_by("ordre_affichage")
    serializer_class = ControleCatalogueSerializer
    filterset_class = ControleCatalogueFilter
    filterset_fields = ["code_section", "actif"]
    permit_list_expands = []