from .models import starlink_ticket_impact_activite
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_impact_activiteSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_impact_activiteAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_impact_activite.objects.all().order_by('nom_impact')
    serializer_class = Insertstarlink_ticket_impact_activiteSerializer
    paggination_class = CustomPagination
    