from .serialisers import *
from .models import equipements
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import equipementsFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class equipementsAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = equipements.objects.all().order_by('-date_creation')
    serializer_class_read = J_equipementsSerializer
    serializer_class_write = I_equipementsSerializer
    filterset_class = equipementsFilter
    permit_list_expands = []
