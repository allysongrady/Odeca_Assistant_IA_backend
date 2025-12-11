import django_filters
from .models import commercial_commande_achat


class commercial_commande_achatFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')
    
    date_commande_date = django_filters.DateFilter(field_name="date_commande", lookup_expr='date')
    date_commande__gte = django_filters.DateFilter(field_name="date_commande", lookup_expr='date__gte')
    date_commande__lte = django_filters.DateFilter(field_name="date_commande", lookup_expr='date__lte')
    
    
    class Meta:
        model = commercial_commande_achat
        fields = [ 
                    'fournisseur_id',
                    'fournisseur_id__type_fournisseur_id',
                    'code_societe',
        ]
