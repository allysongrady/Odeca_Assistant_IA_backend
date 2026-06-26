from .serialisers import *
from .models import project
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import projectFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class projectAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = project.objects.all().order_by('-created_at')
    serializer_class_read = J_projectSerializer
    serializer_class_write = I_projectSerializer
    filterset_class = projectFilter
    permit_list_expands = [
        "bailleur_id",
        "client_id",
        "client_id.type_client",
        "client_id.nature_client_id",
        "statut_id",
    ]
