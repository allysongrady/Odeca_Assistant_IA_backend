from .models import starlink_ticket_contrainte_intervention
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_contrainte_interventionSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_contrainte_interventionAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_contrainte_intervention.objects.all().order_by('nom_contrainte')
    serializer_class = Insertstarlink_ticket_contrainte_interventionSerializer
    paggination_class = CustomPagination
    