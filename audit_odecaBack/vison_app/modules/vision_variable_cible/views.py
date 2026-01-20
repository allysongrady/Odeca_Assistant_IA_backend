from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_variable_cibleFilter
from .models import vision_variable_cible
from .serialisers import *

class vision_variable_cibleAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = vision_variable_cible.objects.all().order_by('id')
    serializer_class_read = J_vision_variable_cibleSerializers 
    serializer_class_write = I_vision_variable_cibleSerializers  
    filterset_class=vision_variable_cibleFilter
    search_fields = ['description']
    permit_list_expands = []
