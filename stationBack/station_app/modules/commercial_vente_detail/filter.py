import django_filters
from .models import commercial_vente_detail


class commercial_vente_detailFilter(django_filters.FilterSet):
    # date_vente_date = django_filters.DateFilter(field_name="date_vente", lookup_expr='date')
    # date_vente__gte = django_filters.DateFilter(field_name="date_vente", lookup_expr='date__gte')
    # date_vente__lte = django_filters.DateFilter(field_name="date_vente", lookup_expr='date__lte')
    class Meta:
        model = commercial_vente_detail
        fields = [ 
            'produit_id',
            'vente_id',
        ]
