import django_filters
from .models import ControleReponse


class ControleReponseFilter(django_filters.FilterSet):
    observation = django_filters.CharFilter(lookup_expr="icontains")
    action_corrective = django_filters.CharFilter(lookup_expr="icontains")

    class Meta:
        model = ControleReponse
        fields = ["fiche_id", "controle_id", "resultat", "corrige"]