import django_filters
from .models import RefConformite

class RefConformiteFilter(django_filters.FilterSet):
    libelle = django_filters.CharFilter(lookup_expr="icontains")
    class Meta:
        model = RefConformite
        fields = ["actif", "code"]