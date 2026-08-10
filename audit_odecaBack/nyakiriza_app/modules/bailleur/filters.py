import django_filters
from .models import bailleur

class bailleurFilter(django_filters.FilterSet):
    created_at = django_filters.DateTimeFilter(field_name='created_at',lookup_expr='date')
    created_at__gte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at__lte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    
    updated_at = django_filters.DateTimeFilter(field_name='updated_at',lookup_expr='date')
    updated_at__gte = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='gte')
    updated_at__lte = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='lte')

  
    class Meta:
        model = bailleur
        fields = [
                "type_bailleur_id",
                "code",
               
                ]
