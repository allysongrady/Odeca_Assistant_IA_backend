import django_filters
from .models import commercial_produit_sous_categorie
class commercial_produit_sous_categorieFilter(django_filters.FilterSet):
    class Meta:
        model = commercial_produit_sous_categorie
        fields = [ 'categorie_id','code_societe',]
