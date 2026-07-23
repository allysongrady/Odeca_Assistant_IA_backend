import django_filters
from .models import sites

class sitesFilter(django_filters.FilterSet):
    date_creation = django_filters.DateTimeFilter(field_name='date_creation',lookup_expr='date')
    date_creation__gte = django_filters.DateTimeFilter(field_name='date_creation', lookup_expr='gte')
    date_creation__lte = django_filters.DateTimeFilter(field_name='date_creation', lookup_expr='lte')
    
    date_modification = django_filters.DateTimeFilter(field_name='date_modification',lookup_expr='date')
    date_modification__gte = django_filters.DateTimeFilter(field_name='date_modification', lookup_expr='gte')
    date_modification__lte = django_filters.DateTimeFilter(field_name='date_modification', lookup_expr='lte')

  
    class Meta:
        model = sites
        fields = [
                'project_id',
                'type_site_id',
                'province_id',
                'commune_id',
                'zone_id',
                'colline_id',
                'source_energie_id',
                'statut_id',
               
                ]
