from .serialisers import *
from .models import starlink_survey_techniciens
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_survey_techniciensFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_survey_techniciensAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_survey_techniciens.objects.all().order_by('-survey_technicien_id')
    serializer_class_read = J_starlink_survey_techniciensSerializer
    serializer_class_write = I_starlink_survey_techniciensSerializer
    filterset_class = starlink_survey_techniciensFilter
    filterset_fields = [
        'survey_id',
        'id_technicien',
    ]
    permit_list_expands = [
        "survey_id",
        "id_technicien"
        ]
    search_fields = [
        'id_technicien__prenom',
        'autre_technicien',
    ]