import django_filters
from .models import StarlinkCanaux

class StarlinkClientFilter(django_filters.FilterSet):
    
    class Meta:
        model = StarlinkCanaux
        fields = [
            'type_canal_id', 
        ]