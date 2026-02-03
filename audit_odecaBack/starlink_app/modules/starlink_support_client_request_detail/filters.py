import django_filters
from .models import starlink_support_client_request_detail

class starlink_support_client_request_detailFilter(django_filters.FilterSet):
    support_request_id__date_insertion = django_filters.DateTimeFilter(field_name='support_request_id__date_insertion',lookup_expr='date')
    support_request_id__date_insertion__gte = django_filters.DateTimeFilter(field_name='support_request_id__date_insertion', lookup_expr='gte')
    support_request_id__date_insertion__lte = django_filters.DateTimeFilter(field_name='support_request_id__date_insertion', lookup_expr='lte')
    class Meta:
        model = starlink_support_client_request_detail
        fields = [
            "support_request_id",
            "sujet_demande_id",
            "action_id",
            "support_request_id__appel_canal_id",
            "support_request_id__client_id",
            "support_request_id__client_id__type_client",
            "support_request_id__user_id",
            "support_request_id__user_id__profil_id",
            "support_request_id__user_id__fonction_id" 
        ]