import django_filters
from .models import commercial_catalogue_produit


class commercial_catalogue_produitFilter(django_filters.FilterSet):
    # date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    # date_insertion__gte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    # date_insertion__lte = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')
    class Meta:
        model = commercial_catalogue_produit
        fields = [ 
            'unite_vente_id',
            'categorie_id',
            'code_societe',
            'sous_categorie_id',
            'sous_categorie_id__categorie_id',
        ]

