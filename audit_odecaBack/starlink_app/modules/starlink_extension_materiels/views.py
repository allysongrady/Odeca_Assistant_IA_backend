from .models import StarlinkExtensionMateriels
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_StarlinkExtensionMaterielsSerializer
from cafe_app.utils import CustomPagination


class StarlinkExtensionMaterielsAPIView(FlexFieldsModelViewSet):
    queryset = StarlinkExtensionMateriels.objects.all().order_by('materiel_id')
    serializer_class = I_StarlinkExtensionMaterielsSerializer
    pagination_class = CustomPagination