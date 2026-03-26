from .models import starlink_ticket_zone_impactee
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_zone_impacteeSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_zone_impacteeAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_zone_impactee.objects.all().order_by('nom_zone_impactee')
    serializer_class = Insertstarlink_ticket_zone_impacteeSerializer
    paggination_class = CustomPagination
    