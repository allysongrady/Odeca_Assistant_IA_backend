import django_filters
from .models import commercial_vente


class commercial_venteFilter(django_filters.FilterSet):
    date_vente_date = django_filters.DateFilter(field_name="date_vente", lookup_expr='date')
    date_vente__gte = django_filters.DateFilter(field_name="date_vente", lookup_expr='date__gte')
    date_vente__lte = django_filters.DateFilter(field_name="date_vente", lookup_expr='date__lte')
    class Meta:
        model = commercial_vente
        fields = [ 'boutique_id',
                    'boutique_id__type_boutique_id',
                    'code_societe',
                    'user_id',
                    'user_id__profil_id',
                    'user_id__fonction_id',
        ]