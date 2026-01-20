from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_valuer_cibleFilter
from .models import vision_valuer_cible
from .serialisers import *

class vision_valuer_cibleAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = vision_valuer_cible.objects.all().order_by('-id')
    serializer_class_read = J_vision_valuer_cibleSerializers 
    serializer_class_write = I_vision_valuer_cibleSerializers  
    filterset_class=vision_valuer_cibleFilter
    search_fields = ['description']
    permit_list_expands = [
    'id_indicateur_cible',

    ]
   