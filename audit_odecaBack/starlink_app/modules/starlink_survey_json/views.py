from .models import starlink_survey_json
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_jsonSerializer
from cafe_app.utils import CustomPagination

class starlink_survey_jsonAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_json.objects.all().order_by('date_insertion')
    serializer_class = Insertstarlink_survey_jsonSerializer
    paggination_class = CustomPagination
    