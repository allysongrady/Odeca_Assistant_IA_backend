import django_filters
from .models import station_prix_produit_historique


class station_prix_produit_historiqueFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion_min = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion_max = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')

    class Meta:
        model = station_prix_produit_historique
        fields = [
            'code_societe',
            'produit_id',
            'station_id',
            'devise_id',
            ]
