import django_filters
from .models import Commande

class commandeFilter(django_filters.FilterSet):
    created_at = django_filters.DateTimeFilter(field_name='created_at',lookup_expr='date')
    created_at__gte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at__lte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    
    updated_at = django_filters.DateTimeFilter(field_name='updated_at',lookup_expr='date')
    updated_at__gte = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='gte')
    updated_at__lte = django_filters.DateTimeFilter(field_name='updated_at', lookup_expr='lte')

  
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
