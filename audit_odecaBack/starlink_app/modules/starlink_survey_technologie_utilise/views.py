from .models import starlink_survey_technologie_utilise
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_technologie_utiliseSerializer
from cafe_app.utils import CustomPagination

class starlink_survey_technologie_utiliseAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_technologie_utilise.objects.all().order_by('description')
    serializer_class = Insertstarlink_survey_technologie_utiliseSerializer
    paggination_class = CustomPagination
    