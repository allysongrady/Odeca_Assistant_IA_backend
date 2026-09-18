import django_filters
from .models import FicheAcceptation


class FicheAcceptationFilter(django_filters.FilterSet):
    statut = django_filters.CharFilter(lookup_expr="exact")
    decision_acceptation = django_filters.CharFilter(lookup_expr="exact")

    class Meta:
        model = FicheAcceptation
        fields = [
            "installation_id",
            "statut",
            "decision_acceptation",
            "date_collecte",
        ]