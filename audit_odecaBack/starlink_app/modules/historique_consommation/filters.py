import django_filters
from .models import historique_consommation

class historique_consommationFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    date_debut = django_filters.DateFilter(field_name='date_debut', lookup_expr='date')
    date_debut__gte = django_filters.DateFilter(field_name='date_debut', lookup_expr='gte')
    date_debut__lte = django_filters.DateFilter(field_name='date_debut', lookup_expr='lte')
    date_fin = django_filters.DateFilter(field_name='date_fin', lookup_expr='date')
    date_fin__gte = django_filters.DateFilter(field_name='date_fin', lookup_expr='gte')
    date_fin__lte = django_filters.DateFilter(field_name='date_fin', lookup_expr='lte')
    class Meta:
        model = historique_consommation
        fields = [
    'acc',
    'sl',
            ]