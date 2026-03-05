from .serialisers import *
from .models import starlink_installation_image_kit
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_installation_image_kitFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installation_image_kitAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_installation_image_kit.objects.all().order_by('-id_installation_image')
    serializer_class_read = J_starlink_installation_image_kitSerializer
    serializer_class_write = I_starlink_installation_image_kitSerializer
    filterset_class = starlink_installation_image_kitFilter
    permit_list_expands = [
        "id_installation"
        ]