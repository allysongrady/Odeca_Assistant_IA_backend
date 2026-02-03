from .serialisers import *
from .models import starlink_survey_images
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_survey_imagesFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_survey_imagesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_survey_images.objects.all().order_by('-survey_image_id')
    serializer_class_read = J_starlink_survey_imagesSerializer
    serializer_class_write = I_starlink_survey_imagesSerializer
    filterset_class = starlink_survey_imagesFilter
    permit_list_expands = [
        "survey_id"
        ]