import django_filters
from .models import starlink_notification
import django_filters


class starlink_notificationFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')


    class Meta:
        model = starlink_notification
        fields = [
            "id",
            "id_user",
            "email"
            
        ]



