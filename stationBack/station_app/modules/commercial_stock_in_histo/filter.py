import django_filters
from .models import commercial_stock_in_histo


class commercial_stock_in_histoFilter(django_filters.FilterSet):
    # date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    # date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    # date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')
    class Meta:
        model = commercial_stock_in_histo
        fields = [ 'produit_id',
                    'boutique_id',
                    'boutique_id.type_boutique_id',
                        ]
