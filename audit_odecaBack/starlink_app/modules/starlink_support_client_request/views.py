from .serialisers import J_starlink_support_client_requestSerializer,I_starlink_support_client_requestSerializer
from cafe_app.utils import CustomPagination
from .models import starlink_support_client_request
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_support_client_requestFilter
from rest_flex_fields.filter_backends import FlexFieldsFilterBackend

class starlink_support_client_requestAPIView(FlexFieldsModelViewSet):
    queryset = starlink_support_client_request.objects.all().order_by('-date_insertion')
    serializer_class_read = J_starlink_support_client_requestSerializer
    serializer_class_write = I_starlink_support_client_requestSerializer
    filterset_class = starlink_support_client_requestFilter
    filter_backends = [FlexFieldsFilterBackend]
    pagination_class=CustomPagination
    permit_list_expands = ["appel_canal_id", "client_id","client_id.type_client","user_id","user_id.profil_id","user_id.fonction_id"]
