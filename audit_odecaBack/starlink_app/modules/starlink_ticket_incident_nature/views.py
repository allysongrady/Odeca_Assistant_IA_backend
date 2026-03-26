from .models import starlink_ticket_incident_nature
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_incident_natureSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_incident_natureAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_incident_nature.objects.all().order_by('nom_nature_incident')
    serializer_class = Insertstarlink_ticket_incident_natureSerializer
    paggination_class = CustomPagination
    