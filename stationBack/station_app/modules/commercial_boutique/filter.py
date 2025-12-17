import django_filters
from .models import commercial_boutique


class commercial_boutiqueFilter(django_filters.FilterSet):
    # date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    # date_insertion_min = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    # date_insertion_max = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')

    class Meta:
        model = commercial_boutique
        fields = [
            'code_societe',
            'type_boutique_id',
         
            ]
