import django_filters
from .models import *
import django_filters

#==============================================================================
class starlink_notification_10_jr_avantFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')


    class Meta:
        model = starlink_notification_10_jr_avant
        fields = [
            "id",
            "id_client",
            "email"    
        ]

#==============================================================================
class starlink_notification_5_jr_avantFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')


    class Meta:
        model = starlink_notification_5_jr_avant
        fields = [
            "id",
            "id_client",
            "email"    
        ]

#==============================================================================
class starlink_notification_13_jr_apresFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')


    class Meta:
        model = starlink_notification_13_jr_apres
        fields = [
            "id",
            "id_client",
            "email"    
        ]



