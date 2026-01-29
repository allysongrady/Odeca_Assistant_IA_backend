import django_filters
from .models import StarlinkClientNature


class StarlinkClientNatureFilter(django_filters.FilterSet):
    """
    Filtres pour les natures de clients Starlink
    """
    
    # Filtre par description (contient, insensible à la casse)
    description = django_filters.CharFilter(
        field_name='description',
        lookup_expr='icontains',
        help_text='Filtrer par description (contient le texte)'
    )
    
    # Filtre par description exacte (insensible à la casse)
    description_exact = django_filters.CharFilter(
        field_name='description',
        lookup_expr='iexact',
        help_text='Filtrer par description exacte'
    )
    
    # Filtre par ID
    id = django_filters.NumberFilter(
        field_name='id',
        help_text='Filtrer par ID'
    )
    
    # Filtre par plage d'IDs
    id_min = django_filters.NumberFilter(
        field_name='id',
        lookup_expr='gte',
        help_text='ID minimum'
    )
    
    id_max = django_filters.NumberFilter(
        field_name='id',
        lookup_expr='lte',
        help_text='ID maximum'
    )

    class Meta:
        model = StarlinkClientNature
        fields = {
            'description': ['exact', 'icontains', 'iexact'],
            'id': ['exact', 'gte', 'lte'],
        }