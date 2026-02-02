from .models import starlink_survey_raison_migration_starlink
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_raison_migration_starlinkSerializer
from cafe_app.utils import CustomPagination

class starlink_survey_raison_migration_starlinkAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_raison_migration_starlink.objects.all().order_by('descr_migre_starlink')
    serializer_class = Insertstarlink_survey_raison_migration_starlinkSerializer
    paggination_class = CustomPagination
    