import django_filters
from .models import commercial_boutique_agent


class commercial_boutique_agentFilter(django_filters.FilterSet):
    # date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    # date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    # date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')
    class Meta:
        model = commercial_boutique_agent
        fields = [ 'id_boutique',
                    'id_boutique__type_boutique_id',
                  
                    'id_user',
                    'id_user__profil_id',
                    'id_user__fonction_id',
        ]
