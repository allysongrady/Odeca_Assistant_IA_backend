from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import station_pompe_index_finalFilter
from .models import station_pompe_index_final
from .serialisers import *

class station_pompe_index_finalAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_pompe_index_final.objects.all().order_by('-id')
    serializer_class_read = J_station_pompe_index_finalSerializers 
    serializer_class_write = I_station_pompe_index_finalSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_pompe_index_finalFilter
    
    permit_list_expands = [
    'index_initial_id',
    'index_initial_id.user_id',
    'index_initial_id.user_id.profil_id',
    'index_initial_id.user_id.fonction_id',
    'index_initial_id.affectation_id',
    'index_initial_id.affectation_id.shift_id',
    'index_initial_id.affectation_id.pompe_id',
    'index_initial_id.affectation_id.pompe_id.citerne_id',
    'index_initial_id.affectation_id.pompe_id.citerne_id.station_id',
    'index_initial_id.affectation_id.pompe_id.citerne_id.produit_id',
    'index_initial_id.affectation_id.pompe_id.user_id',
    'index_initial_id.affectation_id.pompe_id.user_id.profil_id',
    'index_initial_id.affectation_id.pompe_id.user_id.fonction_id',
    'index_initial_id.affectation_id.pompiste_id',
    'index_initial_id.affectation_id.pompiste_id.profil_id',
    'index_initial_id.affectation_id.pompiste_id.fonction_id',
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
]

   