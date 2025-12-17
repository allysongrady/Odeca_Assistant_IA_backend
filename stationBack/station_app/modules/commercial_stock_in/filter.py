import django_filters
from .models import commercial_stock_in

class commercial_stock_inFilter(django_filters.FilterSet):
    class Meta:
        model = commercial_stock_in
        fields = [ 'produit_id',
                    'boutique_id',
                    'code_societe',
                    'boutique_id__type_boutique_id',
                    'produit_id__code_barres',
                    
                        ]