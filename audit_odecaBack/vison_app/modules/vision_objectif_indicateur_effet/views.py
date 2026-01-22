from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_objectif_indicateur_effetFilter
from .models import vision_objectif_indicateur_effet
from .serialisers import *

class vision_objectif_indicateur_effetAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = vision_objectif_indicateur_effet.objects.all().order_by('-id')
    serializer_class_read = J_vision_objectif_indicateur_effetSerializers 
    serializer_class_write = I_vision_objectif_indicateur_effetSerializers  
    filterset_class=vision_objectif_indicateur_effetFilter
    search_fields = ['code']
    permit_list_expands = [
        'id_objectif',
        'id_indicateur_effet',
        'id_objectif.id_pilier',
        'id_objectif.id_objectif',
        'id_objectif.id_pilier.id_pilier',
        'id_objectif.id_pilier.id_institution',
    ]
   