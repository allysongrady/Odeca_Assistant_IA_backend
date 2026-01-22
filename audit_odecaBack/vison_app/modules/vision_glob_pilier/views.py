from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import vision_glob_pilier
from .serialisers import *

class vision_glob_pilierAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = vision_glob_pilier.objects.all().order_by('-id')
    serializer_class_read = J_vision_glob_pilierSerializers 
    serializer_class_write = I_vision_glob_pilierSerializers  
    search_fields = ['description']