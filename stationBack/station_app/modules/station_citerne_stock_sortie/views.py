from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import station_citerne_stock_sortieFilter
from .models import station_citerne_stock_sortie
from .serialisers import *

class station_citerne_stock_sortieAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_citerne_stock_sortie.objects.all().order_by('-id')
    serializer_class_read = J_station_citerne_stock_sortieSerializers 
    serializer_class_write = I_station_citerne_stock_sortieSerializers 
    # filter_backends = [FB,SF]
    # pagination_class=CustomPagination 
    filterset_class=station_citerne_stock_sortieFilter
    search_fields = [
    'citerne_id__station_id__code_societe',]
    
    permit_list_expands = [      
    'citerne_id',
    'citerne_id.station_id', 
    'citerne_id.produit_id', 
    'user_id',
    'user_id.profil_id',     
    'user_id.fonction_id',
]
   