from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_boutiqueFilter
from .models import commercial_boutique
from .serialisers import *
from rest_framework.response import Response
from django.db import transaction
from rest_framework import status

class commercial_boutiqueAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_boutique.objects.all().order_by('-id')
    serializer_class_read = J_commercial_boutiqueSerializers 
    serializer_class_write = I_commercial_boutiqueSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_boutiqueFilter
    
    permit_list_expands = [        
        'type_boutique_id',
        'code_societe',
    ]

    search_fields = [
        'type_boutique_id__description',  
        'code_societe',
    ]
    
   