from .models import starlink_achivage_type_document
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_achivage_type_documentSerializer
from cafe_app.utils import CustomPagination

class starlink_achivage_type_documentAPIView(FlexFieldsModelViewSet):
    queryset = starlink_achivage_type_document.objects.all().order_by('desc_type_doc')
    serializer_class = Insertstarlink_achivage_type_documentSerializer
    # paggination_class = CustomPagination
    