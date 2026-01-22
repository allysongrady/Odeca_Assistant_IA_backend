from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_pilierFilter
from .models import vision_pilier
from .serialisers import *

class vision_pilierAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = vision_pilier.objects.all().order_by('-id')
    serializer_class_read = J_vision_pilierSerializers 
    serializer_class_write = I_vision_pilierSerializers  
    filterset_class=vision_pilierFilter
    search_fields = ['DESCRIPTION']
    permit_list_expands = [
    'id_institution',
    'id_pilier',
]
   