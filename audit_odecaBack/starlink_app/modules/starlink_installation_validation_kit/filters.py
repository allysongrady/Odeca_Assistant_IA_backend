import django_filters
from .models import starlink_installation_validation_kit

class starlink_installation_validation_kitFilter(django_filters.FilterSet):
    # date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    # date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    # date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    class Meta:
        model = starlink_installation_validation_kit
        fields = [
            "installation_starlink_id","id_validation"]