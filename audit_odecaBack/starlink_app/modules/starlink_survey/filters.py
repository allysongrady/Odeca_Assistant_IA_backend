import django_filters
from django.db.models import Q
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
    
    # Filtres pour code_client (champ direct dans starlink_survey)
    # Ces filtres recherchent dans le champ code_client de la table starlink_survey
    code_client = django_filters.CharFilter(field_name='code_client', lookup_expr='icontains')
    code_client__exact = django_filters.CharFilter(field_name='code_client', lookup_expr='exact')
    
    # Filtres pour rechercher dans la table starlink_client
    # Recherche dans la colonne 'code' de starlink_client
    client_code = django_filters.CharFilter(method='filter_by_client_code')
    client_code__exact = django_filters.CharFilter(method='filter_by_client_code_exact')
    
    # Recherche dans la colonne 'code_new' de starlink_client
    client_code_new = django_filters.CharFilter(method='filter_by_client_code_new')
    client_code_new__exact = django_filters.CharFilter(method='filter_by_client_code_new_exact')

    def filter_by_client_code(self, queryset, name, value):
        """
        Filtre les surveys où code_client correspond à la colonne 'code' de starlink_client
        Recherche partielle (ILIKE)
        """
        return queryset.extra(
            where=[
                """EXISTS (
                    SELECT 1 FROM starlink.starlink_client sc 
                    WHERE sc.code ILIKE %s 
                    AND starlink_survey.code_client = sc.code
                )"""
            ],
            params=[f'%{value}%']
        )
    
    def filter_by_client_code_exact(self, queryset, name, value):
        """
        Filtre les surveys où code_client correspond exactement à la colonne 'code' de starlink_client
        """
        return queryset.extra(
            where=[
                """EXISTS (
                    SELECT 1 FROM starlink.starlink_client sc 
                    WHERE sc.code = %s 
                    AND starlink_survey.code_client = sc.code
                )"""
            ],
            params=[value]
        )
    
    def filter_by_client_code_new(self, queryset, name, value):
        """
        Filtre les surveys où code_client correspond à la colonne 'code_new' de starlink_client
        Recherche partielle (ILIKE)
        """
        return queryset.extra(
            where=[
                """EXISTS (
                    SELECT 1 FROM starlink.starlink_client sc 
                    WHERE sc.code_new ILIKE %s 
                    AND starlink_survey.code_client = sc.code_new
                )"""
            ],
            params=[f'%{value}%']
        )
    
    def filter_by_client_code_new_exact(self, queryset, name, value):
        """
        Filtre les surveys où code_client correspond exactement à la colonne 'code_new' de starlink_client
        """
        return queryset.extra(
            where=[
                """EXISTS (
                    SELECT 1 FROM starlink.starlink_client sc 
                    WHERE sc.code_new = %s 
                    AND starlink_survey.code_client = sc.code_new
                )"""
            ],
            params=[value]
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
            'code_client',
        ]
