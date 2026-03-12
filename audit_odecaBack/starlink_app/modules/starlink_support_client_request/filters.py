import django_filters
from .models import starlink_support_client_request

class starlink_support_client_requestFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    # allow querying for records older than a given date (exclude today's entries)
    date_insertion__lt = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lt')
    class Meta:
        model = starlink_support_client_request
        fields = ['client_id','client_id__type_client','client_id__nature_client_id','appel_canal_id','user_id','user_id__profil_id','user_id__fonction_id',"statut","canal_connaissance_id"]
