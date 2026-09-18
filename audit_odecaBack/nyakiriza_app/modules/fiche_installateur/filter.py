import django_filters
from .models import FicheInstallateur

class FicheInstallateurFilter(django_filters.FilterSet):
    class Meta:
        model = FicheInstallateur
        fields = ["fiche_id", "installateur_id", "est_principal"]