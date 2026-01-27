import django_filters
from .models import StarlinkClientKitAbonnement

class StarlinkClientKitAbonnementFilter(django_filters.FilterSet):
    code_client = django_filters.CharFilter(lookup_expr='icontains')
    service_line = django_filters.CharFilter(lookup_expr='icontains')
    site = django_filters.CharFilter(lookup_expr='icontains')
    
    class Meta:
        model = StarlinkClientKitAbonnement
        fields = ['code_client', 'service_line', 'site', 'type_kit', 'type_abonnement']