import django_filters
from .models import SynchronisationOdk

class SynchronisationOdkFilter(django_filters.FilterSet):
    class Meta:
        model = SynchronisationOdk
        fields = ["formulaire_id", "fiche_id"]