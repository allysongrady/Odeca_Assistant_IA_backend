from .serialisers import *
from cafe_app.utils import CustomPagination
from .models import starlink_support_client_request_detail
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_support_client_request_detailFilter
from rest_flex_fields.filter_backends import FlexFieldsFilterBackend

class starlink_support_client_request_detailAPIView(FlexFieldsModelViewSet):
    queryset = starlink_support_client_request_detail.objects.all().order_by('-id')
    serializer_class_read = J_starlink_support_client_request_detailSerializer
    serializer_class_write = I_starlink_support_client_request_detailSerializer
    filterset_class = starlink_support_client_request_detailFilter
    filter_backends = [FlexFieldsFilterBackend]
    pagination_class=CustomPagination
    permit_list_expands = ["support_request_id",
                           "sujet_demande_id",
                           "support_request_id.appel_canal_id",
                           "support_request_id.client_id",
                           "support_request_id.client_id.type_client",
                           "support_request_id.user_id",
                           "support_request_id.user_id.profil_id",
                           "support_request_id.user_id.fonction_id"]
