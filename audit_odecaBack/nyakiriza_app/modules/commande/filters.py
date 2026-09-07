import django_filters
from .models import Commande


class NumberInFilter(django_filters.BaseInFilter, django_filters.NumberFilter):
    pass


class commandeFilter(django_filters.FilterSet):
    created_at = django_filters.DateTimeFilter(field_name='created_at',lookup_expr='date')
    created_at__gte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at__lte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    
    updated_at = django_filters.DateTimeFilter(field_name='updated_at',lookup_expr='date')
    updated_at__gte = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='gte')
    updated_at__lte = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='lte')

    statut_commande_id = NumberInFilter(
        field_name='statut_commande_id',
        lookup_expr='in',
    )
    statut_commande_id__in = NumberInFilter(
        field_name='statut_commande_id',
        lookup_expr='in',
    )

  
    class Meta:
        model = Commande
        fields = [
                'fournisseur_id',
                'statut_commande_id',
                'type_equipement_id',
                'date_commande',
                'date_livraison_prevue',
                'fournisseur_id__pays_id',
                'fournisseur_id__devise_id',
               
                ]
