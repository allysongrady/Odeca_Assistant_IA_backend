from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from rest_framework.response import Response
from .filter import station_citerneFilter
from .models import station_citerne
from rest_framework import status
from django.db import transaction
from datetime import datetime
from .serialisers import *

class station_citerneAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_citerne.objects.all().order_by('-id')
    serializer_class_read = J_station_citerneSerializers 
    serializer_class_write = I_station_citerneSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_citerneFilter
    search_fields = [
        'station_id__code_societe',
        'station_id__nom',
        'station_id__code',
        'station_id__lat',
        'station_id__lon',
        
        ]
    permit_list_expands = [
    'station_id',
    'produit_id',
]
   