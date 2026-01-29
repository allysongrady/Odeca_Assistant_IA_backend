from .models import StarlinkEcheance
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_StarlinkEcheanceSerializer
from cafe_app.utils import CustomPagination
class StarlinkEcheanceAPIView(FlexFieldsModelViewSet):
    queryset = StarlinkEcheance.objects.all().order_by('id')
    serializer_class = I_StarlinkEcheanceSerializer
    pagination_class = CustomPagination