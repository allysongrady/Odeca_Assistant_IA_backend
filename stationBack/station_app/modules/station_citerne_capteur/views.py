from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import station_citerne_capteurFilter
from .models import station_citerne_capteur
from .serialisers import *

class station_citerne_capteurAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_citerne_capteur.objects.all().order_by('-id')
    serializer_class_read = J_station_citerne_capteurSerializers 
    serializer_class_write = I_station_citerne_capteurSerializers  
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
   