from .models import StarlinkInstallationEquipement
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_StarlinkInstallationEquipementSerializer
from cafe_app.utils import CustomPagination


class StarlinkInstallationEquipementAPIView(FlexFieldsModelViewSet):
    queryset = StarlinkInstallationEquipement.objects.all().order_by("id_equipement")
    serializer_class = I_StarlinkInstallationEquipementSerializer
    pagination_class = CustomPagination