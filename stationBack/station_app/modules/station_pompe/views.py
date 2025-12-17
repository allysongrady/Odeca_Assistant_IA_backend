from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import station_pompeFilter
from .models import station_pompe
from .serialisers import *

class station_pompeAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_pompe.objects.all().order_by('-id')
    serializer_class_read = J_station_pompeSerializers 
    serializer_class_write = I_station_pompeSerializers  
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
   