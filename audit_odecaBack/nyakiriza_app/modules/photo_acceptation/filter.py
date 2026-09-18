import django_filters
from .models import PhotoAcceptation

class PhotoAcceptationFilter(django_filters.FilterSet):
    class Meta:
        model = PhotoAcceptation
        fields = ["fiche_id", "photo_type_id"]