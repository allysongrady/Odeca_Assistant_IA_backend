from gestionUtilisateur.utils import DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from .filter import station_fournisseurFilter
from .models import station_fournisseur
from .serialisers import *

class station_fournisseurAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = station_fournisseur.objects.all().order_by('-id')
    serializer_class_read = J_station_fournisseurSerializers 
    serializer_class_write = I_station_fournisseurSerializers 
    filterset_class=station_fournisseurFilter
    
    permit_list_expands = [        
        'type_fournisseur_id',
        'produit_id',
        "pays_id",
 
    ]

    search_fields = [
        'type_fournisseur_id__description', 
        'produit_id__description',
        'code_societe',
    ]
    