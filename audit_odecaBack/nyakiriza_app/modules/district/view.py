from gestionUtilisateur.utils import DynamicExpandMixin
from rest_framework.viewsets import ModelViewSet
from .filter import DistrictFilter
from .models import District
from .serialize import DistrictSerializer


class DistrictAPIView(DynamicExpandMixin, ModelViewSet):
    queryset = District.objects.select_related("province_id").all().order_by("nom")
    serializer_class = DistrictSerializer
    filterset_class = DistrictFilter
    filterset_fields = ["province_id", "actif", "province_id__code_odk"]
    permit_list_expands = ["province_id"]