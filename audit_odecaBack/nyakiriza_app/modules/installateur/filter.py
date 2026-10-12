import django_filters
from .models import Installateur


class InstallateurFilter(django_filters.FilterSet):
    nom_complet = django_filters.CharFilter(lookup_expr="icontains")
    entreprise = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = Installateur
        fields = ["actif", "est_option_autre", "entreprise"]