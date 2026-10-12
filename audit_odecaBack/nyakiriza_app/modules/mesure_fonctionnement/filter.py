import django_filters
from .models import MesureFonctionnement

class MesureFonctionnementFilter(django_filters.FilterSet):
    class Meta:
        model = MesureFonctionnement
        fields = ["fiche_id", "latence_ms"]