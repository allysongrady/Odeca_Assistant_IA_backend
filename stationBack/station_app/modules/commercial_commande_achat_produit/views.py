from gestionUtilisateur.utils import DynamicExpandMixin,CustomPagination
from django_filters.rest_framework import DjangoFilterBackend as FB
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.filters import SearchFilter as SF
from .filter import commercial_commande_achat_produitFilter
from .models import commercial_commande_achat_produit
from .serialisers import *

class commercial_commande_achat_produitAPIView(DynamicExpandMixin,FlexFieldsModelViewSet):
    queryset = commercial_commande_achat_produit.objects.all().order_by('-id')
    serializer_class_read = J_commercial_commande_achat_produitSerializers 
    serializer_class_write = I_commercial_commande_achat_produitSerializers 
    filter_backends = [FB,SF]
    pagination_class=CustomPagination 
    filterset_class=commercial_commande_achat_produitFilter

    permit_list_expands = [
    'commande_achat_id',
    'commande_achat_id.fournisseur_id',
    'commande_achat_id.fournisseur_id.produit_id',
    'commande_achat_id.fournisseur_id.type_fournisseur_id',
    'produit_id',
    'produit_id.unite_vente_id',
    'produit_id.categorie_id',
    'produit_id.sous_categorie_id',
    'produit_id.sous_categorie_id.categorie_id',
    ]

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
    'produit_id__unite_vente_id__description',
    'produit_id__categorie_id__code_societe',
    'produit_id__categorie_id__description',
    'produit_id__sous_categorie_id__categorie_id__code_societe',
    'produit_id__sous_categorie_id__categorie_id__description',
    'produit_id__sous_categorie_id__description',
    'produit_id__produit',
    'produit_id__code_barres',
    'produit_id__description',
    'produit_id__is_perissable',
    'produit_id__code_societe',
    ]