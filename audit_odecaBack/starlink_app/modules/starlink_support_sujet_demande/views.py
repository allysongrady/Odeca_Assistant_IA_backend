from .models import starlink_support_sujet_demande
from cafe_app.utils import CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import I_starlink_support_sujet_demandeSerializer

class starlink_support_sujet_demandeAPIView(FlexFieldsModelViewSet):
    queryset = starlink_support_sujet_demande.objects.all()
    serializer_class = I_starlink_support_sujet_demandeSerializer
    pagination_class = CustomPagination
    