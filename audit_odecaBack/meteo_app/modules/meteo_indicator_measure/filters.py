"""
    Author: Generated
    description: Filtres personnalisés pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
import django_filters
from .models import MeteoIndicatorMeasure


class MeteoIndicatorMeasureFilter(django_filters.FilterSet):
    """Filtres avancés pour les mesures"""
    
    # Filtres de date
    measured_at_after = django_filters.DateTimeFilter(field_name='measured_at', lookup_expr='gte')
    measured_at_before = django_filters.DateTimeFilter(field_name='measured_at', lookup_expr='lte')
    created_at_after = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at_before = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    
    # Filtres de pluie
    rain1hmm_min = django_filters.NumberFilter(field_name='rain1hmm', lookup_expr='gte')
    rain1hmm_max = django_filters.NumberFilter(field_name='rain1hmm', lookup_expr='lte')
    rain3hmm_min = django_filters.NumberFilter(field_name='rain3hmm', lookup_expr='gte')
    rain3hmm_max = django_filters.NumberFilter(field_name='rain3hmm', lookup_expr='lte')
    
    # Filtres d'impact
    has_impact = django_filters.BooleanFilter(method='filter_has_impact')
    has_casualties = django_filters.BooleanFilter(method='filter_has_casualties')
    has_media = django_filters.BooleanFilter(method='filter_has_media')
    
    # Filtres géographiques
    has_coordinates = django_filters.BooleanFilter(method='filter_has_coordinates')
    
    class Meta:
        model = MeteoIndicatorMeasure
        fields = {
            'indicator_id': ['exact', 'in'],
            'indicator_type_source_id': ['exact', 'in'],
            'meteo_status_action_id': ['exact', 'in'],
            'quality': ['exact', 'icontains'],
            'province_id': ['exact', 'in'],
            'commune_id': ['exact', 'in'],
            'zone_id': ['exact', 'in'],
            'colline_id': ['exact', 'in'],
            'observername': ['exact', 'icontains'],
            'observerorg': ['exact', 'icontains'],
            'localauthorityvalidated': ['exact'],
            'waterreacheshouses': ['exact'],
            'roadcut': ['exact'],
        }
    
    def filter_has_impact(self, queryset, name, value):
        """Filtre les mesures avec impact humanitaire"""
        if value:
            return queryset.filter(
                householdsaffected__gt=0
            ) | queryset.filter(
                peopledisplaced__gt=0
            ) | queryset.filter(
                injured__gt=0
            ) | queryset.filter(
                deaths__gt=0
            )
        return queryset.filter(
            householdsaffected__isnull=True,
            peopledisplaced__isnull=True,
            injured__isnull=True,
            deaths__isnull=True
        ) | queryset.filter(
            householdsaffected=0,
            peopledisplaced=0,
            injured=0,
            deaths=0
        )
    
    def filter_has_casualties(self, queryset, name, value):
        """Filtre les mesures avec blessés ou décès"""
        if value:
            return queryset.filter(injured__gt=0) | queryset.filter(deaths__gt=0)
        return queryset.filter(injured__isnull=True, deaths__isnull=True) | queryset.filter(injured=0, deaths=0)
    
    def filter_has_media(self, queryset, name, value):
        """Filtre les mesures avec médias (photos, audio, vidéo)"""
        if value:
            return queryset.filter(
                photo1__isnull=False
            ) | queryset.filter(
                photo2__isnull=False
            ) | queryset.filter(
                audionote__isnull=False
            ) | queryset.filter(
                videoclip__isnull=False
            )
        return queryset.filter(
            photo1__isnull=True,
            photo2__isnull=True,
            audionote__isnull=True,
            videoclip__isnull=True
        )
    
    def filter_has_coordinates(self, queryset, name, value):
        """Filtre les mesures avec coordonnées GPS"""
        if value:
            return queryset.filter(latitude__isnull=False, longitude__isnull=False)
        return queryset.filter(latitude__isnull=True) | queryset.filter(longitude__isnull=True)
