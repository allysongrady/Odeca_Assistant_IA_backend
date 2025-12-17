from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import syst_capteurFilter
from .models import syst_capteur
from .serialisers import *

class syst_capteurAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = syst_capteur.objects.all().order_by('-id')
    serializer_class_read = J_syst_capteurSerializers 
    serializer_class_write = I_syst_capteurSerializers 
    filterset_class=syst_capteurFilter
    search_fields = [
        'statut_id__code_societe',
        'statut_id__nom',
        'statut_id__code',
        'statut_id__lat',
        'statut_id__lon',
        'uid',
        ]
    permit_list_expands = ['statut_id']
   