import django_filters
from .models import StarlinkAncienClientSpidernetFrauduleux


class StarlinkAncienClientSpidernetFrauduleuxFilter(django_filters.FilterSet):
    date_enregistrement = django_filters.DateTimeFilter(field_name='date_enregistrement', lookup_expr='date')
    date_enregistrement__gte = django_filters.DateTimeFilter(field_name='date_enregistrement', lookup_expr='gte')
    date_enregistrement__lte = django_filters.DateTimeFilter(field_name='date_enregistrement', lookup_expr='lte')

    date_resiliation_fibre_optique = django_filters.DateFilter(field_name='date_resiliation_fibre_optique', lookup_expr='exact')
    date_resiliation_fibre_optique__gte = django_filters.DateFilter(field_name='date_resiliation_fibre_optique', lookup_expr='gte')
    date_resiliation_fibre_optique__lte = django_filters.DateFilter(field_name='date_resiliation_fibre_optique', lookup_expr='lte')

    class Meta:
        model = StarlinkAncienClientSpidernetFrauduleux
        fields = ['user_id', 'nif']
