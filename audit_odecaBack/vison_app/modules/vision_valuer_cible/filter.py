import django_filters
from .models import vision_valuer_cible
class vision_valuer_cibleFilter(django_filters.FilterSet):
    class Meta:
        model = vision_valuer_cible
        fields = ["id_indicateur_cible"]
