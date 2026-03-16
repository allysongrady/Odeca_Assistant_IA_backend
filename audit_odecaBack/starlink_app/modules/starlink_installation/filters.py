import django_filters
from django.db.models import Q
from .models import starlink_installation


class starlink_installationFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')

    date_installation = django_filters.DateFilter(field_name='date_installation', lookup_expr='date')
    date_installation__gte = django_filters.DateFilter(field_name='date_installation', lookup_expr='gte')
    date_installation__lte = django_filters.DateFilter(field_name='date_installation', lookup_expr='lte')

    # Filtres sur relations (interdits dans Meta.fields, déclarés explicitement)
    commune_id__PROVINCE_ID = django_filters.NumberFilter(field_name='commune_id__PROVINCE_ID')
    zone_id__COMMUNE_ID = django_filters.NumberFilter(field_name='zone_id__COMMUNE_ID')
    zone_id__COMMUNE_ID__PROVINCE_ID = django_filters.NumberFilter(field_name='zone_id__COMMUNE_ID__PROVINCE_ID')
    colline_id__ZONE_ID = django_filters.NumberFilter(field_name='colline_id__ZONE_ID')
    colline_id__ZONE_ID__COMMUNE_ID = django_filters.NumberFilter(field_name='colline_id__ZONE_ID__COMMUNE_ID')
    colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID = django_filters.NumberFilter(
        field_name='colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID'
    )
    
    # Filtres pour code_client - recherche dans code OU code_new de starlink_client
    code_client = django_filters.CharFilter(method='filter_by_code_client')
    code_client__exact = django_filters.CharFilter(method='filter_by_code_client_exact')
    
    def filter_by_code_client(self, queryset, name, value):
        """
        Filtre les installations où:
        1. code_client (dans starlink_installation) contient la valeur recherchée
        OU
        2. code_client correspond à 'code' OU 'code_new' de starlink_client
        Recherche partielle (ILIKE)
        """
        return queryset.extra(
            where=[
                """(
                    starlink_installation.code_client ILIKE %s
                    OR EXISTS (
                        SELECT 1 FROM starlink.starlink_client sc 
                        WHERE (sc.code ILIKE %s OR sc.code_new ILIKE %s)
                        AND starlink_installation.code_client IN (sc.code, sc.code_new)
                    )
                )"""
            ],
            params=[f'%{value}%', f'%{value}%', f'%{value}%']
        )
    
    def filter_by_code_client_exact(self, queryset, name, value):
        """
        Filtre les installations où:
        1. code_client (dans starlink_installation) correspond exactement à la valeur
        OU
        2. code_client correspond exactement à 'code' OU 'code_new' de starlink_client
        """
        return queryset.extra(
            where=[
                """(
                    starlink_installation.code_client = %s
                    OR EXISTS (
                        SELECT 1 FROM starlink.starlink_client sc 
                        WHERE (sc.code = %s OR sc.code_new = %s)
                        AND starlink_installation.code_client IN (sc.code, sc.code_new)
                    )
                )"""
            ],
            params=[value, value, value]
        )
    
    # Filtres pour rechercher dans la table starlink_client (filtres séparés si besoin)
    # Recherche dans la colonne 'code' de starlink_client uniquement
    client_code = django_filters.CharFilter(method='filter_by_client_code')
    client_code__exact = django_filters.CharFilter(method='filter_by_client_code_exact')
    
    # Recherche dans la colonne 'code_new' de starlink_client uniquement
    client_code_new = django_filters.CharFilter(method='filter_by_client_code_new')
    client_code_new__exact = django_filters.CharFilter(method='filter_by_client_code_new_exact')

    def filter_by_client_code(self, queryset, name, value):
        """
        Filtre les installations où code_client correspond à la colonne 'code' de starlink_client
        Recherche partielle (ILIKE)
        """
        return queryset.extra(
            where=[
                """EXISTS (
                    SELECT 1 FROM starlink.starlink_client sc 
                    WHERE sc.code ILIKE %s 
                    AND starlink_installation.code_client = sc.code
                )"""
            ],
            params=[f'%{value}%']
        )
    
    def filter_by_client_code_exact(self, queryset, name, value):
        """
        Filtre les installations où code_client correspond exactement à la colonne 'code' de starlink_client
        """
        return queryset.extra(
            where=[
                """EXISTS (
                    SELECT 1 FROM starlink.starlink_client sc 
                    WHERE sc.code = %s 
                    AND starlink_installation.code_client = sc.code
                )"""
            ],
            params=[value]
        )
    
    def filter_by_client_code_new(self, queryset, name, value):
        """
        Filtre les installations où code_client correspond à la colonne 'code_new' de starlink_client
        Recherche partielle (ILIKE)
        """
        return queryset.extra(
            where=[
                """EXISTS (
                    SELECT 1 FROM starlink.starlink_client sc 
                    WHERE sc.code_new ILIKE %s 
                    AND starlink_installation.code_client = sc.code_new
                )"""
            ],
            params=[f'%{value}%']
        )
    
    def filter_by_client_code_new_exact(self, queryset, name, value):
        """
        Filtre les installations où code_client correspond exactement à la colonne 'code_new' de starlink_client
        """
        return queryset.extra(
            where=[
                """EXISTS (
                    SELECT 1 FROM starlink.starlink_client sc 
                    WHERE sc.code_new = %s 
                    AND starlink_installation.code_client = sc.code_new
                )"""
            ],
            params=[value]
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
            'type_kit_id',
            'type_abonnement_id',
            'code_client',
        ]
            
  
