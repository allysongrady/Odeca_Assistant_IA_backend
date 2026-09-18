import django_filters
from .models import VCompletudeFiche


class VCompletudeFicheFilter(django_filters.FilterSet):

    class Meta:
        model = VCompletudeFiche
        fields = ["fiche_id"]