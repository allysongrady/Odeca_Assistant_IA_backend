from .models import starlink_ticket_verification_client
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_verification_clientSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_verification_clientAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_verification_client.objects.all().order_by('nom_verification')
    serializer_class = Insertstarlink_ticket_verification_clientSerializer
    paggination_class = CustomPagination
    