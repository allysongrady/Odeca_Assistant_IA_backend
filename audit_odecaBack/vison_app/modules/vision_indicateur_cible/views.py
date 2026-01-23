from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import vision_indicateur_cibleFilter
from .models import vision_indicateur_cible
from .serialisers import *

class vision_indicateur_cibleAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = vision_indicateur_cible.objects.all().order_by('-id')
    serializer_class_read = J_vision_indicateur_cibleSerializers 
    serializer_class_write = I_vision_indicateur_cibleSerializers  
    filterset_class=vision_indicateur_cibleFilter
    search_fields = ['code', 'source_collecte']
    permit_list_expands = [
    'id_indicateur_effet',
    'id_objectif',
    'id_objectif.id_objectif',
    'id_objectif.id_pilier',
    'id_objectif.id_pilier.id_institution',
    'id_indicateur_effet.id_indicateur_effet',
    'id_indicateur_effet.id_objectif',
    'id_indicateur_effet.id_objectif.id_pilier',
    'id_indicateur_effet.id_objectif.id_pilier.id_institution',
    'frequence_id',
    'responsable_id',
    'id_indicateur_cible',
    'id_indicateur_cible.id_indicateur_effet',
    'id_indicateur_cible.id_indicateur_effet.id_objectif',
    'id_indicateur_cible.id_indicateur_effet.id_objectif.id_pilier',
    'id_indicateur_cible.id_indicateur_effet.id_objectif.id_pilier.id_institution',       
    'id_indicateur_cible.id_indicateur_effet.id_objectif.id_pilier.id_pilier',
    'id_indicateur_cible.id_indicateur_effet.id_objectif.id_objectif',
    'id_indicateur_cible.id_indicateur_effet.id_indicateur_effet',
    'id_indicateur_cible.frequence_id',
    'id_indicateur_cible.responsable_id',
    'id_indicateur_cible.id_indicateur_cible',
    'id_variable_cible',
]
   