from .models import starlink_ticket_categorie
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_ticket_categorieSerializer
from cafe_app.utils import CustomPagination

class starlink_ticket_categorieAPIView(FlexFieldsModelViewSet):
    queryset = starlink_ticket_categorie.objects.all().order_by('description')
    serializer_class = Insertstarlink_ticket_categorieSerializer
    paggination_class = CustomPagination
    