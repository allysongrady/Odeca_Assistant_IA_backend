import django_filters
from .models import Site


class SiteFilter(django_filters.FilterSet):
    nom = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Site
        fields = [
            "commune_id",
            "commune_id__district_id",
            "commune_id__district_id__province_id",
            "type_site",
            "actif",
        ]