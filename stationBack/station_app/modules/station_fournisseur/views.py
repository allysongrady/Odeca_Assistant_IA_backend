from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import station_fournisseurFilter
from .models import station_fournisseur
from .serialisers import *

class station_fournisseurAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_fournisseur.objects.all().order_by('-id')
    serializer_class_read = J_station_fournisseurSerializers 
    serializer_class_write = I_station_fournisseurSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_fournisseurFilter
    
    permit_list_expands = [        
        'type_fournisseur_id',
        'produit_id',
        "pays_id",
 
    ]

    search_fields = [
        'type_fournisseur_id__description', 
        'produit_id__description',
        'code_societe',
    ]
    