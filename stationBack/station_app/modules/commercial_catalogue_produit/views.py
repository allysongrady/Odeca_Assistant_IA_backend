from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_catalogue_produitFilter
from .models import commercial_catalogue_produit
from .serialisers import *

class commercial_catalogue_produitAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_catalogue_produit.objects.all().order_by('-id')
    serializer_class_read = J_commercial_catalogue_produitSerializers
    serializer_class_write = I_commercial_catalogue_produitSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_catalogue_produitFilter
    search_fields = [
    'unite_vente_id__description',
    'categorie_id__code_societe',
    'categorie_id__description',
    'sous_categorie_id__categorie_id__code_societe',
    'sous_categorie_id__categorie_id__description',
    'sous_categorie_id__description',
    'produit',
    'code_barres',
    'description',
    'is_perissable',
    'code_societe',
]
    
    
    permit_list_expands = [
    'unite_vente_id',
    'categorie_id',
    'sous_categorie_id',
    'sous_categorie_id.categorie_id',
]
   