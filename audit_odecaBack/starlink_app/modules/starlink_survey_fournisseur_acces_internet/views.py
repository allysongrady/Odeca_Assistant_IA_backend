from .models import starlink_survey_fournisseur_acces_internet
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_survey_fournisseur_acces_internetSerializer
from cafe_app.utils import CustomPagination

class starlink_survey_fournisseur_acces_internetAPIView(FlexFieldsModelViewSet):
    queryset = starlink_survey_fournisseur_acces_internet.objects.all().order_by('descr_fournisseur')
    serializer_class = Insertstarlink_survey_fournisseur_acces_internetSerializer
    paggination_class = CustomPagination
    