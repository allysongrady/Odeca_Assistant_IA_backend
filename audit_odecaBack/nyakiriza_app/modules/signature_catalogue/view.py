from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import SignatureCatalogue
from .serialize import SignatureCatalogueSerializer
from .filter import SignatureCatalogueFilter

class SignatureCatalogueAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = SignatureCatalogue.objects.all().order_by("ordre_affichage")
    serializer_class = SignatureCatalogueSerializer
    filterset_class = SignatureCatalogueFilter
    filterset_fields = ["actif"]
    permit_list_expands = []