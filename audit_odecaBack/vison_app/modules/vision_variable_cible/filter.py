import django_filters
from .models import vision_variable_cible

class vision_variable_cibleFilter(django_filters.FilterSet):
    class Meta:
        model = vision_variable_cible
        fields = []
