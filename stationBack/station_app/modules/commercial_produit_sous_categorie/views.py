from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_produit_sous_categorieFilter
from .models import commercial_produit_sous_categorie
from .serialisers import *

class commercial_produit_sous_categorieAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_produit_sous_categorie.objects.all().order_by('-id')
    serializer_class_read = J_commercial_produit_sous_categorieSerializers 
    serializer_class_write = I_commercial_produit_sous_categorieSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_produit_sous_categorieFilter
    search_fields = [
    'categorie_id__code_societe',
    'categorie_id__description',


    ]
    
    permit_list_expands = [
    'categorie_id'
]
   