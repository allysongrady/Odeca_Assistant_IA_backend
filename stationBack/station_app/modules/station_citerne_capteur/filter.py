import django_filters
from .models import station_citerne_capteur


class station_citerne_capteurFilter(django_filters.FilterSet):


    # ---- date_insertion (DATE) ----
    # date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    # date_insertion_min = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    # date_insertion_max = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')

    class Meta:
        model = station_citerne_capteur
        fields = [
            'code_societe',
            'citerne_id',
            'capteur_id',
            'is_actif',
            'citerne_id__station_id',
            'citerne_id__produit_id',

        ]
