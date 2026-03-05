from .serialisers import *
from .models import starlink_installation_technicien
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_installation_technicienFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installation_technicienAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_installation_technicien.objects.all().order_by('-id_installation_technicien')
    serializer_class_read = J_starlink_installation_technicienSerializer
    serializer_class_write = I_starlink_installation_technicienSerializer
    # filterset_class = starlink_installation_technicienFilter
    permit_list_expands = [
        "installation_id"
        ]