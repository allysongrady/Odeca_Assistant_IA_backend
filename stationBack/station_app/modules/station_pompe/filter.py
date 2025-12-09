import django_filters
from .models import station_pompe


class station_pompeFilter(django_filters.FilterSet):


    # ---- created_at (DATE) ----
    created_at_date = django_filters.DateFilter(field_name="created_at", lookup_expr='date')
    created_at_min = django_filters.DateFilter(field_name="created_at", lookup_expr='date__gte')
    created_at_max = django_filters.DateFilter(field_name="created_at", lookup_expr='date__lte')

    # ---- updated_at (DATE) ----
    updated_at_date = django_filters.DateFilter(field_name="updated_at", lookup_expr='date')
    updated_at_min = django_filters.DateFilter(field_name="updated_at", lookup_expr='date__gte')
    updated_at_max = django_filters.DateFilter(field_name="updated_at", lookup_expr='date__lte')

    class Meta:
        model = station_pompe
        fields = [
            'code_societe',
            'citerne_id',
            'citerne_id__station_id',
            'citerne_id__produit_id',
            'user_id',
            'user_id__profil_id',
            'user_id__fonction_id',
 
]
