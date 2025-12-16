from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_vente_detteFilter
from .models import commercial_vente_dette
from .serialisers import *

class commercial_vente_detteAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_vente_dette.objects.all().order_by('-id')
    serializer_class_read = J_commercial_vente_detteSerializers 
    serializer_class_write = I_commercial_vente_detteSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_vente_detteFilter
    search_fields = [
    'nom_complet',
    'telephone',

    ]
    
    permit_list_expands = [
    'vente_id',
]
