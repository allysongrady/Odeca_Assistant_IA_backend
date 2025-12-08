from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from rest_framework.response import Response
from .filter import station_citerne_capteurFilter
from .models import station_citerne_capteur
from rest_framework import status
from django.db import transaction
from datetime import datetime
from .serialisers import *

class station_citerne_capteurAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_citerne_capteur.objects.all().order_by('-id')
    serializer_class_read = J_station_citerne_capteurSerializers 
    serializer_class_write = I_station_citerne_capteurSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=station_citerne_capteurFilter
    
    search_fields = [
        'capteur_id__description',
        'citerne_id__description',
        'code_societe',
        ]


    permit_list_expands = [
    'citerne_id',
    'citerne_id.station_id',
    'citerne_id.produit_id',
    'capteur_id',
]
   