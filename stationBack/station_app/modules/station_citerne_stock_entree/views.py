from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import station_citerne_stock_entreeFilter
from .models import station_citerne_stock_entree
from rest_framework.filters import OrderingFilter as OF
from .serialisers import *

class station_citerne_stock_entreeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_citerne_stock_entree.objects.all()
    serializer_class_read = J_station_citerne_stock_entreeSerializers 
    serializer_class_write = I_station_citerne_stock_entreeSerializers 
    # filter_backends = [FB,SF,OF]
    # pagination_class=CustomPagination 
    filterset_class=station_citerne_stock_entreeFilter
    search_fields = ['citerne_id__station_id__code_societe',]
    ordering_fields = ['id','date_insertion']

    ordering = ['-id']
    
    permit_list_expands = [
    'citerne_id',
    'citerne_id.station_id',
    'citerne_id.produit_id',
    'fournisseur_id',
    'fournisseur_id.produit_id',
    'fournisseur_id.type_fournisseur_id', 
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
]
   