from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import station_affectationFilter
from .models import station_affectation
from .serialisers import *

class station_affectationAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_affectation.objects.all().order_by('-id')
    serializer_class_read = J_station_affectationSerializers 
    serializer_class_write = I_station_affectationSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_affectationFilter
    
    permit_list_expands = [
    'shift_id',
    'pompe_id',
    'pompe_id.citerne_id',
    'pompe_id.citerne_id.station_id',
    'pompe_id.citerne_id.produit_id',
    'pompe_id.user_id',
    'pompe_id.user_id.profil_id',
    'pompe_id.user_id.fonction_id',
    'pompiste_id',
    'pompiste_id.profil_id',
    'pompiste_id.fonction_id',
    ]
    
    search_fields = [
    'shift_id__description',
    'shift_id__code_societe',
    'pompe_id__reference',
]