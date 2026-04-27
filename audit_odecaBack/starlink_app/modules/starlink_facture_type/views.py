from .models import starlink_facture_type
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_facture_typeSerializer
from cafe_app.utils import CustomPagination
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_facture_typeAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_facture_type.objects.all().order_by('description')
    serializer_class = Insertstarlink_facture_typeSerializer
    # paggination_class = CustomPagination
    