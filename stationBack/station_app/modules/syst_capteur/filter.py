import django_filters
from .models import syst_capteur


class syst_capteurFilter(django_filters.FilterSet):


    # ---- date_insertion (DATE) ----
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion_min = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion_max = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')

    class Meta:
        model = syst_capteur
        fields = [
    'statut_id',
]
