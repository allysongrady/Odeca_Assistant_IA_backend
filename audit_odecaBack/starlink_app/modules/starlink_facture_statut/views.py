from .models import starlink_facture_statut
from rest_flex_fields.views import FlexFieldsModelViewSet
from .serialisers import Insertstarlink_facture_statutSerializer
from cafe_app.utils import CustomPagination
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_facture_statutAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_facture_statut.objects.all().order_by('description')
    serializer_class = Insertstarlink_facture_statutSerializer
    # paggination_class = CustomPagination
    