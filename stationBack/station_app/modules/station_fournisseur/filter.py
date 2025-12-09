import django_filters
from .models import station_fournisseur


class station_fournisseurFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion_min = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion_max = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')

    class Meta:
        model = station_fournisseur
        fields = [
            'produit_id',
            'code_societe',
            'type_fournisseur_id',
           
            ]
