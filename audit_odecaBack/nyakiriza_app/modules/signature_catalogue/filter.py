import django_filters
from .models import SignatureCatalogue

class SignatureCatalogueFilter(django_filters.FilterSet):
    class Meta:
        model = SignatureCatalogue
        fields = ["actif"]