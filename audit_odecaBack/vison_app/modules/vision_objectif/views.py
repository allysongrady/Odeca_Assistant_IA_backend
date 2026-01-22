from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_objectifFilter
from .models import vision_objectif
from .serialisers import *

class vision_objectifAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = vision_objectif.objects.all().order_by('-id')
    serializer_class_read = J_vision_objectifSerializers 
    serializer_class_write = I_vision_objectifSerializers  
    filterset_class=vision_objectifFilter
    search_fields = ['code']
    permit_list_expands = [
        'id_pilier',
        'id_objectif',
        'id_pilier.id_pilier',
        'id_pilier.id_institution',
    ]
   