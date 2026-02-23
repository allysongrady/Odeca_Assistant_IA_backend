from .models import StarlinkAutreFrais
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_StarlinkAutreFraisSerializer
from cafe_app.utils import CustomPagination


class StarlinkAutreFraisAPIView(FlexFieldsModelViewSet):
    queryset = StarlinkAutreFrais.objects.all().order_by('autre_frais_id')
    serializer_class = I_StarlinkAutreFraisSerializer
    pagination_class = CustomPagination