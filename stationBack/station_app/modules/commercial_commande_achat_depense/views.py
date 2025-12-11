from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_commande_achat_depenseFilter
from .models import commercial_commande_achat_depense
from .serialisers import *

class commercial_commande_achat_depenseAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_commande_achat_depense.objects.all().order_by('-id')
    serializer_class_read = J_commercial_commande_achat_depenseSerializers 
    serializer_class_write = I_commercial_commande_achat_depenseSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_commande_achat_depenseFilter
    search_fields = [
    'qte_achat',

    ]
    
    permit_list_expands = [
    'commande_achat_id',
    'devise_id',
    'type_depense_id'

]

