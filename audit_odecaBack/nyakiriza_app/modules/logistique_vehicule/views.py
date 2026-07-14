from .serialisers import InsertLogistiqueVehiculeSerializer
from .models import LogistiqueVehicule
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin

class LogistiqueVehiculeAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = LogistiqueVehicule.objects.all().order_by()
    serializer_class_read = InsertLogistiqueVehiculeSerializer
    serializer_class_write = InsertLogistiqueVehiculeSerializer
