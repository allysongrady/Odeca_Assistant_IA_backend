import django_filters
from .models import starlink_installation_validation_kit

class starlink_installation_validation_kitFilter(django_filters.FilterSet):
    # date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    # date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    # date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    class Meta:
        model = starlink_installation_validation_kit
        fields = [
            'installation_starlink_id',
            'installation_starlink_id__province_id',
            'installation_starlink_id__commune_id',
            'installation_starlink_id__commune_id__PROVINCE_ID',
            'installation_starlink_id__zone_id',
            'installation_starlink_id__zone_id__COMMUNE_ID',
            'installation_starlink_id__zone_id__COMMUNE_ID__PROVINCE_ID',
            'installation_starlink_id__colline_id',
            'installation_starlink_id__colline_id__ZONE_ID',
            'installation_starlink_id__colline_id__ZONE_ID__COMMUNE_ID',
            'installation_starlink_id__colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
            'installation_starlink_id__type_kit_id',
            'installation_starlink_id__type_abonnement_id',
            'id_validation',
            ]