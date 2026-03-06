import django_filters
from .models import starlink_installation_technicien

class starlink_installation_technicienFilter(django_filters.FilterSet):
    # date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    # date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    # date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    class Meta:
        model = starlink_installation_technicien
        fields = [
            'id_installation',
    'id_installation__province_id',
    'id_installation__commune_id',
    'id_installation__commune_id__PROVINCE_ID',
    'id_installation__zone_id',
    'id_installation__zone_id__COMMUNE_ID',
    'id_installation__zone_id__COMMUNE_ID__PROVINCE_ID',
    'id_installation__colline_id',
    'id_installation__colline_id__ZONE_ID',
    'id_installation__colline_id__ZONE_ID__COMMUNE_ID',
    'id_installation__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
            ]