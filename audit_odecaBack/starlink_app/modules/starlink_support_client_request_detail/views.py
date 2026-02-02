from .serialisers import *
from cafe_app.utils import CustomPagination
from .models import starlink_support_client_request_detail
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_support_client_request_detailFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_support_client_request_detailAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = starlink_support_client_request_detail.objects.all().order_by('-id')
    serializer_class_read = J_starlink_support_client_request_detailSerializer
    serializer_class_write = I_starlink_support_client_request_detailSerializer
    filterset_class = starlink_support_client_request_detailFilter
    pagination_class=CustomPagination
    permit_list_expands = ["support_request_id",
                           "sujet_demande_id",
                           "action_id",
                           "support_request_id.appel_canal_id",
                           "support_request_id.client_id",
                           "support_request_id.client_id.type_client",
                           "support_request_id.user_id",
                           "support_request_id.user_id.profil_id",
                           "support_request_id.user_id.fonction_id"]
