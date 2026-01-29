from .serialisers import *
from .models import starlink_notification_request
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_notification_requestFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_notification_requestAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification_request.objects.all().order_by('-date_insertion')
    serializer_class_read = J_starlink_notification_requestSerializer
    serializer_class_write = I_starlink_notification_requestSerializer
    filterset_class = starlink_notification_requestFilter
    permit_list_expands = ["echeance_id", "type_notification_id","user_id","user_id.profil_id","user_id.fonction_id"]