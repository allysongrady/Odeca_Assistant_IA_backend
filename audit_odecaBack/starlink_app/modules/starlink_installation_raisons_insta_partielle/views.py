from .models import starlink_installation_raisons_insta_partielle
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_StarlinkInstallationRaisonsInstaPartielleSerializer
from cafe_app.utils import CustomPagination


class StarlinkInstallationRaisonsInstaPartielleAPIView(FlexFieldsModelViewSet):
    queryset = starlink_installation_raisons_insta_partielle.objects.all().order_by('id_raison_insta_partielle')
    serializer_class = I_StarlinkInstallationRaisonsInstaPartielleSerializer
    pagination_class = CustomPagination