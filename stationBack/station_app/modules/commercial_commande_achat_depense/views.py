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
    'commande_achat_id__fournisseur_id__produit_id__description',
    'commande_achat_id__fournisseur_id__type_fournisseur_id__description',
    'commande_achat_id__fournisseur_id__code_societe',
    'commande_achat_id__fournisseur_id__nom_fournisseur',
    'commande_achat_id__fournisseur_id__telephone',
    'commande_achat_id__fournisseur_id__email',
    'commande_achat_id__fournisseur_id__pays',
    'commande_achat_id__num_ref',
    'commande_achat_id__type_commande',
    'commande_achat_id__code_societe',
    'type_depense_id__description',
    'devise_id__description',

    ]
    
    permit_list_expands = [
    'commande_achat_id',
    'commande_achat_id.fournisseur_id',
    'commande_achat_id.fournisseur_id.produit_id',
    'commande_achat_id.fournisseur_id.type_fournisseur_id',
    'type_depense_id',
    'devise_id',

]
