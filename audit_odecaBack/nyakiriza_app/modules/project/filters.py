import django_filters
from ..bailleur.models import bailleur
from ..site_status.models import site_status
from .models import project

class projectFilter(django_filters.FilterSet):
    # Date filters
    created_at = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='date')
    created_at__gte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at__lte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    
    # Additional date filters for updated_at
    updated_at = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='date')
    updated_at__gte = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='gte')
    updated_at__lte = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='lte')
    
    # Date filters for start_date and end_date
    start_date = django_filters.DateFilter(field_name='start_date')
    start_date__gte = django_filters.DateFilter(field_name='start_date', lookup_expr='gte')
    start_date__lte = django_filters.DateFilter(field_name='start_date', lookup_expr='lte')
    end_date = django_filters.DateFilter(field_name='end_date')
    end_date__gte = django_filters.DateFilter(field_name='end_date', lookup_expr='gte')
    end_date__lte = django_filters.DateFilter(field_name='end_date', lookup_expr='lte')
    
    # Text filters for code and name
    code = django_filters.CharFilter(field_name='code', lookup_expr='icontains')
    name = django_filters.CharFilter(field_name='name', lookup_expr='icontains')
    description = django_filters.CharFilter(field_name='description', lookup_expr='icontains')
    
    # Numeric filters
    target_sites__gte = django_filters.NumberFilter(field_name='target_sites', lookup_expr='gte')
    target_sites__lte = django_filters.NumberFilter(field_name='target_sites', lookup_expr='lte')
    target_starlink_kits__gte = django_filters.NumberFilter(field_name='target_starlink_kits', lookup_expr='gte')
    target_starlink_kits__lte = django_filters.NumberFilter(field_name='target_starlink_kits', lookup_expr='lte')
    target_qos_routers__gte = django_filters.NumberFilter(field_name='target_qos_routers', lookup_expr='gte')
    target_qos_routers__lte = django_filters.NumberFilter(field_name='target_qos_routers', lookup_expr='lte')
    
    # Budget filters
    budget_amount__gte = django_filters.NumberFilter(field_name='budget_amount', lookup_expr='gte')
    budget_amount__lte = django_filters.NumberFilter(field_name='budget_amount', lookup_expr='lte')
    budget_currency = django_filters.NumberFilter(field_name='budget_currency')
    
    # Foreign key filters with related model lookups
    bailleur_name = django_filters.CharFilter(field_name='bailleur__name', lookup_expr='icontains')
    client_name = django_filters.CharFilter(field_name='client__name', lookup_expr='icontains')
    
    # Boolean/choice filters if needed
    # has_budget = django_filters.BooleanFilter(field_name='budget_amount', lookup_expr='isnull', exclude=True)
    
    class Meta:
        model = project
        fields = {
            'id': ['exact'],
            'bailleur_id': ['exact'],
            'client_id': ['exact'],
            'statut_id': ['exact'],
            'code': ['exact', 'icontains'],
            'name': ['exact', 'icontains'],
            'description': ['icontains'],
            'start_date': ['exact', 'gte', 'lte'],
            'end_date': ['exact', 'gte', 'lte'],
            'target_sites': ['exact', 'gte', 'lte'],
            'target_starlink_kits': ['exact', 'gte', 'lte'],
            'target_qos_routers': ['exact', 'gte', 'lte'],
            'budget_amount': ['exact', 'gte', 'lte'],
            'budget_currency': ['exact'],
            'created_at': ['exact', 'gte', 'lte', 'date'],
            'updated_at': ['exact', 'gte', 'lte', 'date'],
        }