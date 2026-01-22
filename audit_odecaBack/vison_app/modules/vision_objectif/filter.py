import django_filters
from .models import vision_objectif

class vision_objectifFilter(django_filters.FilterSet):
    class Meta:
        model = vision_objectif
        fields = [
            'id_pilier',
            'id_objectif',
            'code',
            'id_pilier__id_institution',
        ]
