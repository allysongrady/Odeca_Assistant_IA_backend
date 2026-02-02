from .models import starlink_survey_travaux_requis
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_travaux_requisSerializer
from cafe_app.utils import CustomPagination

class starlink_survey_travaux_requisAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_travaux_requis.objects.all().order_by('travail_requis')
    serializer_class = Insertstarlink_survey_travaux_requisSerializer
    paggination_class = CustomPagination
    