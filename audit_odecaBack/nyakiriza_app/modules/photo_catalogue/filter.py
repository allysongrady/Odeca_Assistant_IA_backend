import django_filters
from .models import PhotoCatalogue

class PhotoCatalogueFilter(django_filters.FilterSet):
    class Meta:
        model = PhotoCatalogue
        fields = ["code_section", "obligatoire", "actif"]