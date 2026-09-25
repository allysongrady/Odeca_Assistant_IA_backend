import django_filters
from .models import FicheAcceptation


class FicheAcceptationFilter(django_filters.FilterSet):
    statut = django_filters.CharFilter(lookup_expr="exact")
    decision_acceptation = django_filters.CharFilter(lookup_expr="exact")
    numero_kit = django_filters.CharFilter(
        field_name="installation_id__numero_kit", lookup_expr="icontains"
    )

    class Meta:
        model = FicheAcceptation
        fields = [
            "installation_id",
            "numero_kit",
            "statut",
            "decision_acceptation",
            "date_collecte",
        ]