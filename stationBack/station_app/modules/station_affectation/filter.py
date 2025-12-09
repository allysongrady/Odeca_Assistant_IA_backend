import django_filters
from .models import station_affectation


class station_affectationFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr="date")
    date_insertion_min = django_filters.DateFilter(field_name="date_insertion", lookup_expr="date__gte")
    date_insertion_max = django_filters.DateFilter(field_name="date_insertion", lookup_expr="date__lte")

    class Meta:
        model = station_affectation
        fields = [
            'code_societe',
            'shift_id',
            'pompe_id',
            'pompe_id__citerne_id',
            'pompe_id__citerne_id__station_id',
            'pompe_id__citerne_id__produit_id',
            'pompe_id__user_id',
            'pompe_id__user_id__profil_id',
            'pompe_id__user_id__fonction_id',
            'pompiste_id',
            'pompiste_id__profil_id',
            'pompiste_id__fonction_id',
        ]
