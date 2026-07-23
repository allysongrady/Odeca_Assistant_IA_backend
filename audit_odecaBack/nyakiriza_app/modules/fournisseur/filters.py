import django_filters
from .models import fournisseur

class fournisseurFilter(django_filters.FilterSet):
    created_at = django_filters.DateTimeFilter(field_name='created_at',lookup_expr='date')
    created_at__gte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at__lte = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
 
  
    class Meta:
        model = fournisseur
        fields = [
                "pays_id",
                "devise_id"
               
                ]
