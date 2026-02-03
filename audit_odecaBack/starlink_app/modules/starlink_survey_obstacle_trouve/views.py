from .models import starlink_survey_obstacle_trouve
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_obstacle_trouveSerializer
from cafe_app.utils import CustomPagination

class starlink_survey_obstacle_trouveAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_obstacle_trouve.objects.all().order_by('descr_obtacle_trouve')
    serializer_class = Insertstarlink_survey_obstacle_trouveSerializer
    paggination_class = CustomPagination
    