from .serialisers import *
from .models import starlink_survey_utilisation_prevue
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_survey_utilisation_prevueFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_survey_utilisation_prevueAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_survey_utilisation_prevue.objects.all().order_by('-survey_utilisation_prevue_id')
    serializer_class_read = J_starlink_survey_utilisation_prevueSerializer
    serializer_class_write = I_starlink_survey_utilisation_prevueSerializer
    filterset_class = starlink_survey_utilisation_prevueFilter
    filterset_fields = [
        'survey_id',
        'utilisation_prevue_id',
    ]
    permit_list_expands = [
        "survey_id",
        "utilisation_prevue_id"
    ]