from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import InstallateurFilter
from .models import Installateur
from .serialize import InstallateurSerializer


class InstallateurAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = Installateur.objects.all().order_by("nom_complet")
    serializer_class = InstallateurSerializer
    filterset_class = InstallateurFilter
    filterset_fields = ["actif", "est_option_autre"]
    permit_list_expands = []