import django_filters
from .models import Commune


class CommuneFilter(django_filters.FilterSet):
    nom = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Commune
        fields = ["district_id", "district_id__province_id", "actif"]