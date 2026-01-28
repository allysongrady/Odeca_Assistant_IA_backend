from .models import starlink_type_notification
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_type_notificationSerializer

class starlink_type_notificationAPIView(FlexFieldsModelViewSet):
    queryset = starlink_type_notification.objects.all().order_by('id')
    serializer_class = Insertstarlink_type_notificationSerializer
    