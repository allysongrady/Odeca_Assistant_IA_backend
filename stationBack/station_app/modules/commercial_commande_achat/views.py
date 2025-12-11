from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_commande_achatFilter
from .models import commercial_commande_achat
from .serialisers import *

class commercial_commande_achatAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_commande_achat.objects.all().order_by('-id')
    serializer_class_read = J_commercial_commande_achatSerializers 
    serializer_class_write = I_commercial_commande_achatSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_commande_achatFilter
    search_fields = [

    'num_ref',
    'code_societe',
    ]
    
    permit_list_expands = [      
    'fournisseur_id',
    'fournisseur_id.produit_id', 
    'fournisseur_id.type_fournisseur_id', 

]
   