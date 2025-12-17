from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import station_pompe_index_initialFilter
from .models import station_pompe_index_initial
from .serialisers import *

class station_pompe_index_initialAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_pompe_index_initial.objects.all().order_by('-id')
    serializer_class_read = J_station_pompe_index_initialSerializers 
    serializer_class_write = I_station_pompe_index_initialSerializers 
    filterset_class=station_pompe_index_initialFilter

    permit_list_expands = [
    'user_id',
    'user_id.profil_id',
    'user_id.fonction_id',
    'affectation_id',
    'affectation_id.shift_id',
    'affectation_id.pompe_id',
    'affectation_id.pompe_id.citerne_id',
    'affectation_id.pompe_id.citerne_id.station_id',
    'affectation_id.pompe_id.citerne_id.produit_id',
    'affectation_id.pompe_id.user_id',
    'affectation_id.pompe_id.user_id.profil_id',
    'affectation_id.pompe_id.user_id.fonction_id',
    'affectation_id.pompiste_id',
    'affectation_id.pompiste_id.profil_id',
    'affectation_id.pompiste_id.fonction_id',
]

    search_fields = [
        'user_id__prenom',
        'user_id__code_societe',
        'affectation_id__shift_id__description',
        'affectation_id__shift_id__code_societe',
    ]
    
    