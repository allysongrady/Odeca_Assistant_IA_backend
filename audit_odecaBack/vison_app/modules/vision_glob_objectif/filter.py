import django_filters
from .models import vision_glob_objectif

class vision_glob_objectifFilter(django_filters.FilterSet):
    class Meta:
        model = vision_glob_objectif
        fields = ['description']