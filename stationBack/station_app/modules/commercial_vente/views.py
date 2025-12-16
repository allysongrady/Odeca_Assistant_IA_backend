from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_venteFilter
from .models import commercial_vente
from .serialisers import *

class commercial_venteAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_vente.objects.all().order_by('-id')
    serializer_class_read = J_commercial_venteSerializers 
    serializer_class_write = I_commercial_venteSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_venteFilter
    search_fields = [
    'boutique_id__nom',
    'boutique_id__code_societe',
    'user_id__nom',
    'user_id__prenom',

    ]
    
    permit_list_expands = [
    'boutique_id',
    'boutique_id.type_boutique_id',
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
]
   