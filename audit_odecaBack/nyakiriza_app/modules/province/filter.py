import django_filters
from .models import Province


class ProvinceFilter(django_filters.FilterSet):
    nom = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Province
        fields = ["actif", "nom", "code_odk"]