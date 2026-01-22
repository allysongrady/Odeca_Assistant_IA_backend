from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_glob_objectifFilter
from .models import vision_glob_objectif
from .serialisers import *

class vision_glob_objectifAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = vision_glob_objectif.objects.all().order_by('-id')
    serializer_class_read = J_vision_glob_objectifSerializers 
    serializer_class_write = I_vision_glob_objectifSerializers  
    filterset_class = vision_glob_objectifFilter
    search_fields = ['description']
    permit_list_expands = []