from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_stock_in_histoFilter
from .models import commercial_stock_in_histo
from .serialisers import *



class commercial_stock_in_histoAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_stock_in_histo.objects.all().order_by('-id')
    serializer_class_read = J_commercial_stock_in_histoSerializers 
    serializer_class_write = I_commercial_stock_in_histoSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_stock_in_histoFilter
    
    search_fields = []
    permit_list_expands = [
    'boutique_id',
    'boutique_id.type_boutique_id',
    'produit_id',
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
    'commande_achat_id',
    'commande_achat_id.fournisseur_id',
    'commande_achat_id.fournisseur_id.produit_id',
    'commande_achat_id.fournisseur_id.type_fournisseur_id',  
]