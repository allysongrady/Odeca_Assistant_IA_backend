from .models import starlink_ticket_activite_impactee
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_activite_impacteeSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_activite_impacteeAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_activite_impactee.objects.all().order_by('nom_activite')
    serializer_class = Insertstarlink_ticket_activite_impacteeSerializer
    paggination_class = CustomPagination
    