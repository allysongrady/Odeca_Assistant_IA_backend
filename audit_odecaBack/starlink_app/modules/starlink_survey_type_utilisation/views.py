from .models import starlink_survey_type_utilisation
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_type_utilisationSerializer
from cafe_app.utils import CustomPagination

class starlink_survey_type_utilisationAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_type_utilisation.objects.all().order_by('desc_utilisation')
    serializer_class = Insertstarlink_survey_type_utilisationSerializer
    paggination_class = CustomPagination
    