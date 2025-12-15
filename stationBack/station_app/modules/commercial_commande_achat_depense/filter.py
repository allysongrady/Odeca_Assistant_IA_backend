import django_filters
from .models import commercial_commande_achat_depense


class commercial_commande_achat_depenseFilter(django_filters.FilterSet):
    # date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    # date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    # date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')
    class Meta:
        model = commercial_commande_achat_depense
        fields = [  
                    'commande_achat_id',
                    'commande_achat_id__fournisseur_id',
                    'commande_achat_id__fournisseur_id__produit_id',
                    'commande_achat_id__fournisseur_id__type_fournisseur_id',
                    'type_depense_id',
                    'devise_id',
                  ]





