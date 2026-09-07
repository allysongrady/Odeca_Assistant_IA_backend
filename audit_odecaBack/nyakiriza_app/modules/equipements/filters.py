import django_filters
from .models import equipements

class equipementsFilter(django_filters.FilterSet):
    date_creation = django_filters.DateTimeFilter(field_name='date_creation',lookup_expr='date')
    date_creation__gte = django_filters.DateTimeFilter(field_name='date_creation', lookup_expr='gte')
    date_creation__lte = django_filters.DateTimeFilter(field_name='date_creation', lookup_expr='lte')

    date_modification = django_filters.DateTimeFilter(field_name='date_modification',lookup_expr='date')
    date_modification__gte = django_filters.DateTimeFilter(field_name='date_modification', lookup_expr='gte')
    date_modification__lte = django_filters.DateTimeFilter(field_name='date_modification', lookup_expr='lte')


    class Meta:
        model = equipements
        fields = [
                "device_id",
                "type_equipement_id",
                "statut_id",
                "numero_kit",
                "numero_serie",
                "ligne_service",
                "entrepot_id",
                "projet_id",
                ]
