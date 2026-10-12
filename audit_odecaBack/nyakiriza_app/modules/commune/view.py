from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import CommuneFilter
from .models import Commune
from .serialize import CommuneSerializer


class CommuneAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = (
        Commune.objects.select_related("district_id", "district_id__province_id")
        .all()
        .order_by("nom")
    )
    serializer_class = CommuneSerializer
    filterset_class = CommuneFilter
    filterset_fields = ["district_id", "district_id__province_id", "actif"]
    permit_list_expands = ["district_id", "district_id.province_id"]