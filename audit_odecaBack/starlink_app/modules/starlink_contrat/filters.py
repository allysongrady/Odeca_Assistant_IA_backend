import django_filters
from .models import starlink_contrat

class starlink_contratFilter(django_filters.FilterSet):
    date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')

    date_contrat = django_filters.DateFilter(field_name='date_contrat', lookup_expr='exact')
    date_contrat__gte = django_filters.DateFilter(field_name='date_contrat', lookup_expr='gte')
    date_contrat__lte = django_filters.DateFilter(field_name='date_contrat', lookup_expr='lte')
    class Meta:
        model = starlink_contrat
        fields = [
                "type_kit_id",
                "type_abonnement_id",
                "client_id",
                'client_id__type_client',
                'client_id__nature_client_id',
                "user_id",
                "user_id__profil_id",
                "user_id__fonction_id"]
