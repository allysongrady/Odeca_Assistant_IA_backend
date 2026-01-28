from .models import starlink_echeance
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_echeanceSerializer

class starlink_echeanceAPIView(FlexFieldsModelViewSet):
    queryset = starlink_echeance.objects.all().order_by('id')
    serializer_class = Insertstarlink_echeanceSerializer