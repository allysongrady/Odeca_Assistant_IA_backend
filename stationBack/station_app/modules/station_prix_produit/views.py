from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import station_prix_produitFilter
from .models import station_prix_produit
from .serialisers import *

class station_prix_produitAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_prix_produit.objects.all().order_by('-id')
    serializer_class_read = J_station_prix_produitSerializers 
    serializer_class_write = I_station_prix_produitSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_prix_produitFilter
    
    permit_list_expands = [        
        'produit_id',
        'station_id',
        'devise_id',
    ]

    search_fields = [
        'produit_id__description', 
        'station_id__code_societe',
        'station_id__description', 
        'station_id__code',        
        'devise_id__description',  
        'code_societe',
    ]
    