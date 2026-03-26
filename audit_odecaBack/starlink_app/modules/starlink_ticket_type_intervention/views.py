from .models import starlink_ticket_type_intervention
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_type_interventionSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_type_interventionAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_type_intervention.objects.all().order_by('nom_type_intervention')
    serializer_class = Insertstarlink_ticket_type_interventionSerializer
    paggination_class = CustomPagination
    