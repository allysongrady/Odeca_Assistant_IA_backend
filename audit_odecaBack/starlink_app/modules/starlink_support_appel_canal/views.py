from .models import starlink_support_appel_canal
from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_starlink_support_appel_canalSerializer

class starlink_support_appel_canalAPIView(FlexFieldsModelViewSet):
    queryset = starlink_support_appel_canal.objects.all()
    serializer_class = I_starlink_support_appel_canalSerializer
    pagination_class = CustomPagination
    