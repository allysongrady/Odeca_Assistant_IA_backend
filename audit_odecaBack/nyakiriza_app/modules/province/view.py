from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import ProvinceFilter
from .models import Province
from .serialize import ProvinceSerializer


class ProvinceAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = Province.objects.all().order_by("nom")
    serializer_class = ProvinceSerializer
    filterset_class = ProvinceFilter
    filterset_fields = ["actif", "code_odk"]
    permit_list_expands = []