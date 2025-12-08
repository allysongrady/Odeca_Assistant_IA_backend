from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from rest_framework.response import Response
from .filter import station_pompeFilter
from .models import station_pompe
from rest_framework import status
from django.db import transaction
from datetime import datetime
from .serialisers import *

class station_pompeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_pompe.objects.all().order_by('-id')
    serializer_class_read = J_station_pompeSerializers 
    serializer_class_write = I_station_pompeSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_pompeFilter
    search_fields = [
        'user_id__nom',
        'user_id__prenom',
        'citerne_id__description',
        "code_societe",
        
        
        ]
    permit_list_expands = [
    'citerne_id',
    'citerne_id.station_id',
    'citerne_id.produit_id',
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
]
   