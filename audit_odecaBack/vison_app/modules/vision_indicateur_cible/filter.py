import django_filters
from .models import vision_indicateur_cible
class vision_indicateur_cibleFilter(django_filters.FilterSet):
    class Meta:
        model = vision_indicateur_cible
        fields = ["id_indicateur_effet"]
