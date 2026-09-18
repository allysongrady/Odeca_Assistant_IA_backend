from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .models import PhotoCatalogue
from .serialize import PhotoCatalogueSerializer
from .filter import PhotoCatalogueFilter

class PhotoCatalogueAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = PhotoCatalogue.objects.all().order_by("ordre_affichage")
    serializer_class = PhotoCatalogueSerializer
    filterset_class = PhotoCatalogueFilter
    filterset_fields = ["code_section", "actif"]
    permit_list_expands = []