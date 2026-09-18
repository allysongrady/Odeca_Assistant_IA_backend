import django_filters
from .models import District


class DistrictFilter(django_filters.FilterSet):
    nom = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = District
        fields = ["province_id", "actif", "type_district"]