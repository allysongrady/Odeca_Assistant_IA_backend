import django_filters
from .models import SiteReference


class SiteReferenceFilter(django_filters.FilterSet):
    nom_reference = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = SiteReference
        fields = ["site_id", "phase", "entreprise", "lot", "actif"]