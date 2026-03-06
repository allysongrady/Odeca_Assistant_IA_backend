import django_filters
from .models import starlink_archivage


class starlink_archivageFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    class Meta:
        model = starlink_archivage
        fields = [
            'user_id',
            'client_id',
            'id_type_doc',
            'user_id__profil_id',
            'user_id__fonction_id',
            "client_id",
            'client_id__type_client',
            'client_id__nature_client_id',
        ]
