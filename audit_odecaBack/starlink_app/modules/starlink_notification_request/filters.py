import django_filters
from .models import starlink_notification_request

class starlink_notification_requestFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    class Meta:
        model = starlink_notification_request
        fields = ["echeance_id", "type_notification_id","user_id","user_id__profil_id","user_id__fonction_id"]