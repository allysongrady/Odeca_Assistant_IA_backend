from .serialisers import *
from .models import starlink_kit_contenu_box
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_kit_contenu_boxFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_kit_contenu_boxAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_kit_contenu_box.objects.all().order_by('-id')
    serializer_class_read = J_starlink_kit_contenu_boxSerializer
    serializer_class_write = I_starlink_kit_contenu_boxSerializer
    filterset_class = starlink_kit_contenu_boxFilter
    permit_list_expands = ["type_kit_id"]
