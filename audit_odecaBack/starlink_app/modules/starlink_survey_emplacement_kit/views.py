from .models import starlink_survey_emplacement_kit
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_emplacement_kitSerializer
from cafe_app.utils import CustomPagination

class starlink_survey_emplacement_kitAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_emplacement_kit.objects.all().order_by('emplacement')
    serializer_class = Insertstarlink_survey_emplacement_kitSerializer
    paggination_class = CustomPagination
    