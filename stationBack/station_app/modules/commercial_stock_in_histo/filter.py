import django_filters
from .models import commercial_stock_in_histo


class commercial_stock_in_histoFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')
    class Meta:
        model = commercial_stock_in_histo
        fields = [ 'boutique_id',
                    'code_societe',
                    'boutique_id__type_boutique_id',
                    'produit_id',
                    'user_id',
                    'user_id__profil_id',
                    'user_id__fonction_id',
                    'commande_achat_id',
                    'commande_achat_id__fournisseur_id',
                    'commande_achat_id__fournisseur_id__produit_id',
                    'commande_achat_id__fournisseur_id__type_fournisseur_id',
                        ]
