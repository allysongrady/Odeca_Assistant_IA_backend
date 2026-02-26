from .models import StarlinkInstallationNiveauSignal
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_StarlinkInstallationNiveauSignalSerializer
from cafe_app.utils import CustomPagination


class StarlinkInstallationNiveauSignalAPIView(FlexFieldsModelViewSet):
    queryset = StarlinkInstallationNiveauSignal.objects.all().order_by("id_niveau_signal")
    serializer_class = I_StarlinkInstallationNiveauSignalSerializer
    pagination_class = CustomPagination
    
    search_fields = [
      'niveau_signal',
    ]