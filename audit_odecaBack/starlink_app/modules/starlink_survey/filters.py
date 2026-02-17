import django_filters
from .models import starlink_survey


class starlink_surveyFilter(django_filters.FilterSet):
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
        model = starlink_survey
        fields = [
            'province_id',
            'commune_id',
            'zone_id',
            'colline_id',
            'emplacement_id',
            'id_json',
            'obtacle_trouve_id',
            'travaux_id',
            'raison_migration_starlink_id',
            'fournisseur_id',
            'technologie_utilise_id',
        ]
