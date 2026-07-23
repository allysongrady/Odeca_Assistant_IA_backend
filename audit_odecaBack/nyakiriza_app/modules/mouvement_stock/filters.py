import django_filters
from .models import MouvementStock

class MouvementStockFilter(django_filters.FilterSet):
    date_mouvement = django_filters.DateTimeFilter(field_name='date_mouvement',lookup_expr='date')
    date_mouvement__gte = django_filters.DateTimeFilter(field_name='date_mouvement', lookup_expr='gte')
    date_mouvement__lte = django_filters.DateTimeFilter(field_name='date_mouvement', lookup_expr='lte')
 
  
    class Meta:
        model = MouvementStock
        fields = [
                'type_equipement_id', 'commande_id', 'type_mouvement_id',
        'utilisateur_id', 'utilisateur_id__profil_id',
        'utilisateur_id__fonction_id',
               
                ]
