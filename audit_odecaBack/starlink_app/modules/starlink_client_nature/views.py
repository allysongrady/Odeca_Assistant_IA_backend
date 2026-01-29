from .models import starlink_client_nature
from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_starlink_client_natureSerializer

class starlink_client_natureAPIView(FlexFieldsModelViewSet):
    queryset = starlink_client_nature.objects.all()
    serializer_class = I_starlink_client_natureSerializer
    pagination_class = CustomPagination
    