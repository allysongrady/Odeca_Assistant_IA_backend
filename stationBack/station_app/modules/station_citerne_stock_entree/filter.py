import django_filters
from .models import station_citerne_stock_entree


class station_citerne_stock_entreeFilter(django_filters.FilterSet):
    class Meta:
        model = station_citerne_stock_entree
        fields = [ 'citerne_id',
                    'citerne_id__station_id',
                    'citerne_id__produit_id',
                    'fournisseur_id',
                    'fournisseur_id__produit_id',
                    'fournisseur_id__type_fournisseur_id',
                    'user_id',
                    'user_id__profil_id',
                    'user_id__fonction_id',
        ]
