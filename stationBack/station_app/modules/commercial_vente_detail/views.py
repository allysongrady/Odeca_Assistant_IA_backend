from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_vente_detailFilter
from .models import commercial_vente_detail
from .serialisers import *

class commercial_vente_detailAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_vente_detail.objects.all().order_by('-id')
    serializer_class_read = J_commercial_vente_detailSerializers 
    serializer_class_write = I_commercial_vente_detailSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_vente_detailFilter
    search_fields = [
    'quantite',
    'prix_vente',

    ]
    
    permit_list_expands = [
    'vente_id',
    'produit_id',
    'produit_id__code_barres',
]
