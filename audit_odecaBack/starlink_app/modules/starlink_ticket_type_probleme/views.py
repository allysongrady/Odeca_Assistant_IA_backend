from .models import starlink_ticket_type_probleme
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_type_problemeSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_type_problemeAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_type_probleme.objects.all().order_by('nom_type_probleme')
    serializer_class = Insertstarlink_ticket_type_problemeSerializer
    paggination_class = CustomPagination
    