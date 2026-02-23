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
    start_after = django_filters.DateTimeFilter(field_name='start', lookup_expr='gte')
    start_before = django_filters.DateTimeFilter(field_name='start', lookup_expr='lte')
    end_after = django_filters.DateTimeFilter(field_name='end', lookup_expr='gte')
    end_before = django_filters.DateTimeFilter(field_name='end', lookup_expr='lte')
    today_after = django_filters.DateFilter(field_name='today', lookup_expr='gte')
    today_before = django_filters.DateFilter(field_name='today', lookup_expr='lte')
    observeddate_after = django_filters.DateFilter(field_name='observeddate', lookup_expr='gte')
    observeddate_before = django_filters.DateFilter(field_name='observeddate', lookup_expr='lte')
    
    # Filtres de pluie
    rain1hmm_min = django_filters.NumberFilter(field_name='rain1hmm', lookup_expr='gte')
    rain1hmm_max = django_filters.NumberFilter(field_name='rain1hmm', lookup_expr='lte')
    rain3hmm_min = django_filters.NumberFilter(field_name='rain3hmm', lookup_expr='gte')
    rain3hmm_max = django_filters.NumberFilter(field_name='rain3hmm', lookup_expr='lte')
    rain1hvaluemm_min = django_filters.NumberFilter(field_name='rain1hvaluemm', lookup_expr='gte')
    rain1hvaluemm_max = django_filters.NumberFilter(field_name='rain1hvaluemm', lookup_expr='lte')
    rain3hvaluemm_min = django_filters.NumberFilter(field_name='rain3hvaluemm', lookup_expr='gte')
    rain3hvaluemm_max = django_filters.NumberFilter(field_name='rain3hvaluemm', lookup_expr='lte')
    
    # Filtres de coordonnées
    latitude_min = django_filters.NumberFilter(field_name='latitude', lookup_expr='gte')
    latitude_max = django_filters.NumberFilter(field_name='latitude', lookup_expr='lte')
    longitude_min = django_filters.NumberFilter(field_name='longitude', lookup_expr='gte')
    longitude_max = django_filters.NumberFilter(field_name='longitude', lookup_expr='lte')
    
    # Filtres d'impact
    householdsaffected_min = django_filters.NumberFilter(field_name='householdsaffected', lookup_expr='gte')
    householdsaffected_max = django_filters.NumberFilter(field_name='householdsaffected', lookup_expr='lte')
    peopledisplaced_min = django_filters.NumberFilter(field_name='peopledisplaced', lookup_expr='gte')
    peopledisplaced_max = django_filters.NumberFilter(field_name='peopledisplaced', lookup_expr='lte')
    injured_min = django_filters.NumberFilter(field_name='injured', lookup_expr='gte')
    injured_max = django_filters.NumberFilter(field_name='injured', lookup_expr='lte')
    deaths_min = django_filters.NumberFilter(field_name='deaths', lookup_expr='gte')
    deaths_max = django_filters.NumberFilter(field_name='deaths', lookup_expr='lte')
    watermarkcm_min = django_filters.NumberFilter(field_name='watermarkcm', lookup_expr='gte')
    watermarkcm_max = django_filters.NumberFilter(field_name='watermarkcm', lookup_expr='lte')
    
    # Filtres personnalisés
    has_impact = django_filters.BooleanFilter(method='filter_has_impact')
    has_casualties = django_filters.BooleanFilter(method='filter_has_casualties')
    has_media = django_filters.BooleanFilter(method='filter_has_media')
    has_coordinates = django_filters.BooleanFilter(method='filter_has_coordinates')
    
    class Meta:
        model = MeteoIndicatorMeasure
        fields = {
            # ID principal
            'id': ['exact', 'in', 'gt', 'gte', 'lt', 'lte'],
            
            # Relations
            'indicator_id': ['exact', 'in'],
            'indicator_type_source_id': ['exact', 'in'],
            'meteo_status_action_id': ['exact', 'in'],
            'priority_needs_id': ['exact', 'in'],
            'admin_id': ['exact', 'in'],
            'meteo_rule_id': ['exact', 'in'],
            'pilier': ['exact', 'in'],
            
            # Localisation
            'quality': ['exact', 'icontains'],
            'province_id': ['exact', 'in'],
            'commune_id': ['exact', 'in'],
            'zone_id': ['exact', 'in'],
            'colline_id': ['exact', 'in'],
            'latitude': ['exact'],
            'longitude': ['exact'],
            
            # Dates
            'measured_at': ['exact'],
            'start': ['exact'],
            'end': ['exact'],
            'today': ['exact'],
            'observeddate': ['exact'],
            'created_at': ['exact'],
            
            # Observateur
            'deviceid': ['exact', 'icontains'],
            'observername': ['exact', 'icontains'],
            'observerorg': ['exact', 'icontains'],
            
            # Pluie 1h
            'rain1hmode': ['exact', 'icontains'],
            'rain1hmm': ['exact'],
            'rain1hintensity': ['exact', 'icontains'],
            'rain1hvaluemm': ['exact'],
            
            # Pluie 3h
            'rain3hmode': ['exact', 'icontains'],
            'rain3hmm': ['exact'],
            'rain3hintensity': ['exact', 'icontains'],
            'rain3hvaluemm': ['exact'],
            
            # Météo
            'wind': ['exact', 'icontains'],
            'meteocomment': ['icontains'],
            
            # Hydrologie
            'waterlevelclass': ['exact', 'icontains'],
            'watermarkcm': ['exact'],
            'riverrise30m': ['exact', 'icontains'],
            'waterreacheshouses': ['exact'],
            'roadcut': ['exact'],
            'hydrocomment': ['icontains'],
            
            # Impact
            'householdsaffected': ['exact'],
            'peopledisplaced': ['exact'],
            'injured': ['exact'],
            'deaths': ['exact'],
            'impactcomment': ['icontains'],
            
            # Médias
            'photo1': ['isnull'],
            'photo2': ['isnull'],
            'audionote': ['isnull'],
            'videoclip': ['isnull'],
            
            # Validation
            'localauthorityvalidated': ['exact'],
            'authorityname': ['exact', 'icontains'],
            'proposedindicatorlevel': ['exact', 'icontains'],
            
            # Autres
            'est_diffuse': ['exact'],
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
