from .models import starlink_notification_consommation
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_notification_consommationSerializer
from cafe_app.utils import CustomPagination
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_notification_consommationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_notification_consommation.objects.all().order_by('id')
    serializer_class = Insertstarlink_notification_consommationSerializer
    # paggination_class = CustomPagination
    