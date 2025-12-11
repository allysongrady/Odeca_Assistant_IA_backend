import django_filters
from .models import station_citerne_stock_sortie


class station_citerne_stock_sortieFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')
    class Meta:
        model = station_citerne_stock_sortie
        fields = [ 
                    'citerne_id',
                    'code_societe',
                    'citerne_id__station_id',
                    'citerne_id__produit_id',
                    'user_id',
                    'user_id__profil_id',    
                    'user_id__fonction_id',
        ]
