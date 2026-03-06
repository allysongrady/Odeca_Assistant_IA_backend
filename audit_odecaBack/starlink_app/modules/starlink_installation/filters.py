import django_filters
from .models import starlink_installation


class starlink_installationFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')

    # Filtres sur relations (interdits dans Meta.fields, déclarés explicitement)
    commune_id__PROVINCE_ID = django_filters.NumberFilter(field_name='commune_id__PROVINCE_ID')
    zone_id__COMMUNE_ID = django_filters.NumberFilter(field_name='zone_id__COMMUNE_ID')
    zone_id__COMMUNE_ID__PROVINCE_ID = django_filters.NumberFilter(field_name='zone_id__COMMUNE_ID__PROVINCE_ID')
    colline_id__ZONE_ID = django_filters.NumberFilter(field_name='colline_id__ZONE_ID')
    colline_id__ZONE_ID__COMMUNE_ID = django_filters.NumberFilter(field_name='colline_id__ZONE_ID__COMMUNE_ID')
    colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID = django_filters.NumberFilter(
        field_name='colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID'
    )

    class Meta:
        model = starlink_installation
        fields = [
            'province_id',
            'commune_id',
            'commune_id__PROVINCE_ID',
            'zone_id',
            'zone_id__COMMUNE_ID',
            'zone_id__COMMUNE_ID__PROVINCE_ID',
            'colline_id',
            'colline_id__ZONE_ID',
            'colline_id__ZONE_ID__COMMUNE_ID',
            'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
]
            
  
