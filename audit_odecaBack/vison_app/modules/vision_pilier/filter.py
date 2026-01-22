import django_filters
from .models import vision_pilier
class vision_pilierFilter(django_filters.FilterSet):
    class Meta:
        model = vision_pilier
        fields = ['id_institution', 'id_pilier', 'code']
