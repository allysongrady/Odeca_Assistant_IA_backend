import django_filters
from .models import ControleCatalogue

class ControleCatalogueFilter(django_filters.FilterSet):
    class Meta:
        model = ControleCatalogue
        fields = ["code_section", "actif"]