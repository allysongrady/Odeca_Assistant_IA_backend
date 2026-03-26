from .models import starlink_ticket_type_demande_package
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_type_demande_packageSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_type_demande_packageAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_type_demande_package.objects.all().order_by('nom_type_demande')
    serializer_class = Insertstarlink_ticket_type_demande_packageSerializer
    paggination_class = CustomPagination
    