from .serialisers import *
from .models import starlink_installation_validation_kit
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_installation_validation_kitFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_installation_validation_kitAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_installation_validation_kit.objects.all().order_by('-id_validation_starlink_kit')
    serializer_class_read = J_starlink_installation_validation_kitSerializer
    serializer_class_write = I_starlink_installation_validation_kitSerializer
    filterset_class = starlink_installation_validation_kitFilter
    permit_list_expands = [
        "installation_starlink_id"
        ]