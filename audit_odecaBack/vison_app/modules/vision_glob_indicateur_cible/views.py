from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .models import vision_glob_indicateur_cible
from .serialisers import *

class vision_glob_indicateur_cibleAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = vision_glob_indicateur_cible.objects.all().order_by('-id')
    serializer_class_read = J_vision_glob_indicateur_cibleSerializers 
    serializer_class_write = I_vision_glob_indicateur_cibleSerializers  
    search_fields = ['description']