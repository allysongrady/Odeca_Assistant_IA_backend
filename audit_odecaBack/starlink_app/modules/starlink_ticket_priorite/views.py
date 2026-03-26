from .models import starlink_ticket_priorite
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_prioriteSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_prioriteAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_priorite.objects.all().order_by('nom_priorite')
    serializer_class = Insertstarlink_ticket_prioriteSerializer
    paggination_class = CustomPagination
    