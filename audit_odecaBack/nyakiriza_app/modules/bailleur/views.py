from .serialisers import *
from .models import bailleur
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import bailleurFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class bailleurAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = bailleur.objects.all().order_by('-created_at')
    serializer_class_read = J_bailleurSerializer
    serializer_class_write = I_bailleurSerializer
    filterset_class = bailleurFilter
    permit_list_expands = [
    "type_bailleur_id",
    
    ]
