from .serialisers import *
from .models import starlink_contrat
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filters import starlink_contratFilter
from gestionUtilisateur.utils import DynamicExpandMixin

class starlink_contratAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = starlink_contrat.objects.all().order_by('-date_insertion')
    serializer_class_read = J_starlink_contratSerializer
    serializer_class_write = I_starlink_contratSerializer
    filterset_class = starlink_contratFilter
    permit_list_expands = [
    "type_kit_id",
    "type_abonnement_id",
    "client_id",
    'client_id.type_client',
    'client_id.nature_client_id',
    "user_id",
    "user_id.profil_id",
    "user_id.fonction_id"]
