import django_filters
from .models import starlink_survey_techniciens

class starlink_survey_techniciensFilter(django_filters.FilterSet):
    # date_insertion = django_filters.DateTimeFilter(field_name='date_insertion',lookup_expr='date')
    # date_insertion__gte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte')
    # date_insertion__lte = django_filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte')
    class Meta:
        model = starlink_survey_techniciens
        fields = [
            "survey_id"]