import django_filters
from .models import station_citerne_stock_sortie


class station_citerne_stock_sortieFilter(django_filters.FilterSet):
    class Meta:
        model = station_citerne_stock_sortie
        fields = [ 'citerne_id',
                    'citerne_id__station_id',
                    'citerne_id__produit_id',
                    'user_id',
                    'user_id__profil_id',    
                    'user_id__fonction_id',
        ]
