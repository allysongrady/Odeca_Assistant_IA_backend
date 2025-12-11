import django_filters
from .models import station_citerne_stock


class station_citerne_stockFilter(django_filters.FilterSet):
    class Meta:
        model = station_citerne_stock
        fields = [ 'citerne_id',
                    'code_societe',
                    'citerne_id__station_id',
                    'citerne_id__produit_id',
        ]
