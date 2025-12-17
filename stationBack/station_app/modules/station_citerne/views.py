from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import station_citerneFilter
from .models import station_citerne
from .serialisers import *

class station_citerneAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_citerne.objects.all().order_by('-id')
    serializer_class_read = J_station_citerneSerializers 
    serializer_class_write = I_station_citerneSerializers 
    filterset_class=station_citerneFilter
    search_fields = [
        'station_id__code_societe',
        'station_id__nom',
        'station_id__code',
        'code_societe',
        
        ]
    permit_list_expands = [
        'station_id',
        'produit_id',
    ]
   