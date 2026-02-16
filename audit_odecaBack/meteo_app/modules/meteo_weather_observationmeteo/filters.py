"""
Filtres pour les observations météo (meteo_weather_observationmeteo).
"""
import django_filters
from .models import MeteoWeatherStationObservation


class MeteoWeatherObservationFilter(django_filters.FilterSet):
    """Filtres pour la liste des observations météo."""

    # --- Dates ---
    obs_time_utc_after = django_filters.DateTimeFilter(field_name='obs_time_utc', lookup_expr='gte')
    obs_time_utc_before = django_filters.DateTimeFilter(field_name='obs_time_utc', lookup_expr='lte')
    obs_time_local_after = django_filters.DateTimeFilter(field_name='obs_time_local', lookup_expr='gte')
    obs_time_local_before = django_filters.DateTimeFilter(field_name='obs_time_local', lookup_expr='lte')
    created_at_after = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at_before = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    updated_at_after = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='gte')
    updated_at_before = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='lte')

    # --- Station & statut ---
    station_id = django_filters.CharFilter(field_name='station_id', lookup_expr='exact')
    station_id_in = django_filters.CharFilter(method='filter_station_id_in')
    qc_status = django_filters.NumberFilter(field_name='qc_status', lookup_expr='exact')
    qc_status_in = django_filters.CharFilter(method='filter_qc_status_in')
    alert_processed = django_filters.BooleanFilter(field_name='alert_processed')

    # --- Epoch (plage) ---
    epoch_min = django_filters.NumberFilter(field_name='epoch', lookup_expr='gte')
    epoch_max = django_filters.NumberFilter(field_name='epoch', lookup_expr='lte')

    # --- Température ---
    temp_high_min = django_filters.NumberFilter(field_name='temp_high', lookup_expr='gte')
    temp_high_max = django_filters.NumberFilter(field_name='temp_high', lookup_expr='lte')
    temp_low_min = django_filters.NumberFilter(field_name='temp_low', lookup_expr='gte')
    temp_low_max = django_filters.NumberFilter(field_name='temp_low', lookup_expr='lte')
    temp_avg_min = django_filters.NumberFilter(field_name='temp_avg', lookup_expr='gte')
    temp_avg_max = django_filters.NumberFilter(field_name='temp_avg', lookup_expr='lte')

    # --- Humidité ---
    humidity_high_min = django_filters.NumberFilter(field_name='humidity_high', lookup_expr='gte')
    humidity_high_max = django_filters.NumberFilter(field_name='humidity_high', lookup_expr='lte')
    humidity_low_min = django_filters.NumberFilter(field_name='humidity_low', lookup_expr='gte')
    humidity_low_max = django_filters.NumberFilter(field_name='humidity_low', lookup_expr='lte')
    humidity_avg_min = django_filters.NumberFilter(field_name='humidity_avg', lookup_expr='gte')
    humidity_avg_max = django_filters.NumberFilter(field_name='humidity_avg', lookup_expr='lte')

    # --- Vent ---
    windspeed_high_min = django_filters.NumberFilter(field_name='windspeed_high', lookup_expr='gte')
    windspeed_high_max = django_filters.NumberFilter(field_name='windspeed_high', lookup_expr='lte')
    windspeed_avg_min = django_filters.NumberFilter(field_name='windspeed_avg', lookup_expr='gte')
    windspeed_avg_max = django_filters.NumberFilter(field_name='windspeed_avg', lookup_expr='lte')
    windgust_high_min = django_filters.NumberFilter(field_name='windgust_high', lookup_expr='gte')
    windgust_high_max = django_filters.NumberFilter(field_name='windgust_high', lookup_expr='lte')
    winddir_avg = django_filters.NumberFilter(field_name='winddir_avg', lookup_expr='exact')

    # --- Pression ---
    pressure_max_min = django_filters.NumberFilter(field_name='pressure_max', lookup_expr='gte')
    pressure_max_max = django_filters.NumberFilter(field_name='pressure_max', lookup_expr='lte')
    pressure_min_min = django_filters.NumberFilter(field_name='pressure_min', lookup_expr='gte')
    pressure_min_max = django_filters.NumberFilter(field_name='pressure_min', lookup_expr='lte')

    # --- Précipitations ---
    precip_rate_min = django_filters.NumberFilter(field_name='precip_rate', lookup_expr='gte')
    precip_rate_max = django_filters.NumberFilter(field_name='precip_rate', lookup_expr='lte')
    precip_total_min = django_filters.NumberFilter(field_name='precip_total', lookup_expr='gte')
    precip_total_max = django_filters.NumberFilter(field_name='precip_total', lookup_expr='lte')

    # --- UV / radiation ---
    uv_high_min = django_filters.NumberFilter(field_name='uv_high', lookup_expr='gte')
    uv_high_max = django_filters.NumberFilter(field_name='uv_high', lookup_expr='lte')
    solar_radiation_high_min = django_filters.NumberFilter(field_name='solar_radiation_high', lookup_expr='gte')
    solar_radiation_high_max = django_filters.NumberFilter(field_name='solar_radiation_high', lookup_expr='lte')

    # Recherche sur le code station (relation station)
    station_id_icontains = django_filters.CharFilter(field_name='station__station_id', lookup_expr='icontains')

    class Meta:
        model = MeteoWeatherStationObservation
        fields = {
            'id': ['exact', 'in', 'gt', 'gte', 'lt', 'lte'],
            'station_id': ['exact'],
            'qc_status': ['exact', 'in'],
            'alert_processed': ['exact'],
            'obs_time_utc': ['exact'],
            'obs_time_local': ['exact'],
            'epoch': ['exact', 'gte', 'lte'],
            'temp_high': ['exact', 'gte', 'lte'],
            'temp_low': ['exact', 'gte', 'lte'],
            'temp_avg': ['exact', 'gte', 'lte'],
            'humidity_high': ['exact', 'gte', 'lte'],
            'humidity_low': ['exact', 'gte', 'lte'],
            'humidity_avg': ['exact', 'gte', 'lte'],
            'windspeed_high': ['exact', 'gte', 'lte'],
            'windspeed_low': ['exact', 'gte', 'lte'],
            'windspeed_avg': ['exact', 'gte', 'lte'],
            'windgust_high': ['exact', 'gte', 'lte'],
            'windgust_low': ['exact', 'gte', 'lte'],
            'windgust_avg': ['exact', 'gte', 'lte'],
            'pressure_max': ['exact', 'gte', 'lte'],
            'pressure_min': ['exact', 'gte', 'lte'],
            'precip_rate': ['exact', 'gte', 'lte'],
            'precip_total': ['exact', 'gte', 'lte'],
            'uv_high': ['exact', 'gte', 'lte'],
            'solar_radiation_high': ['exact', 'gte', 'lte'],
        }

    def filter_station_id_in(self, queryset, name, value):
        if not value:
            return queryset
        codes = [s.strip() for s in value.split(',') if s.strip()]
        if not codes:
            return queryset
        return queryset.filter(station_id__in=codes)

    def filter_qc_status_in(self, queryset, name, value):
        if not value:
            return queryset
        try:
            ids = [int(x.strip()) for x in value.split(',') if x.strip()]
            if not ids:
                return queryset
            return queryset.filter(qc_status__in=ids)
        except ValueError:
            return queryset
