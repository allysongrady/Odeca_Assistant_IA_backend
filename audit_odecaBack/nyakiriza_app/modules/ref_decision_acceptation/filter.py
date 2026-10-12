import django_filters
from .models import RefDecisionAcceptation

class RefDecisionAcceptationFilter(django_filters.FilterSet):
    libelle = django_filters.CharFilter(lookup_expr="icontains")
    class Meta:
        model = RefDecisionAcceptation
        fields = ["actif", "code"]