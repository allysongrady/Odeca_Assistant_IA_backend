from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_boutique_agentFilter
from .models import commercial_boutique_agent
from .serialisers import *

class commercial_boutique_agentAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_boutique_agent.objects.all().order_by('-id')
    serializer_class_read = J_commercial_boutique_agentSerializers 
    serializer_class_write = I_commercial_boutique_agentSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_boutique_agentFilter
    search_fields = [
    'id_boutique__nom',
    'id_boutique__code_societe',
    'id_user__nom',
    'id_user__prenom',

    ]
    
    permit_list_expands = [
    'id_boutique',
    'id_boutique.type_boutique_id',
    'id_user',
    'id_user.profil_id',
    'id_user.fonction_id',
]
   