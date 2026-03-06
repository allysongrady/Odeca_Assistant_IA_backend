from .models import starlink_installation_validation
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_installation_validationSerializer
from cafe_app.utils import CustomPagination

class starlink_installation_validationAPIView(FlexFieldsModelViewSet):
    queryset = starlink_installation_validation.objects.all().order_by('desc_validation')
    serializer_class = Insertstarlink_installation_validationSerializer
    paggination_class = CustomPagination
    