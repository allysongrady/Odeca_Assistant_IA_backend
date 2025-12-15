import django_filters
from .models import commercial_commande_achat_produit


class commercial_commande_achat_produitFilter(django_filters.FilterSet):
    # date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    # date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    # date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')
    class Meta:
        model = commercial_commande_achat_produit
        fields = [ 'commande_achat_id',
                    'commande_achat_id__fournisseur_id',
                    'commande_achat_id__fournisseur_id__produit_id',
                    'commande_achat_id__fournisseur_id__type_fournisseur_id',
                    'produit_id',
                    'produit_id__unite_vente_id',
                    'produit_id__categorie_id',
                    'produit_id__sous_categorie_id',
                    'produit_id__sous_categorie_id__categorie_id',
                     ]



