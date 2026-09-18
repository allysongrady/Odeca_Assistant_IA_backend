from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import RefConformite
from .serialize import RefConformiteSerializer
from .filter import RefConformiteFilter

class RefConformiteAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = RefConformite.objects.all().order_by("ordre_affichage")
    serializer_class = RefConformiteSerializer
    filterset_class = RefConformiteFilter
    filterset_fields = ["actif"]
    permit_list_expands = []