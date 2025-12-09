import django_filters
from .models import station_pompe_index_initial


class station_pompe_index_initialFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion_min = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion_max = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')

    class Meta:
        model = station_pompe_index_initial
        fields = [
            "is_cloture",
            "code_societe",
            'user_id',
            'user_id__profil_id',
            'user_id__fonction_id',
            'affectation_id',
            'affectation_id__shift_id',
            'affectation_id__pompe_id',
            'affectation_id__pompe_id__citerne_id',
            'affectation_id__pompe_id__citerne_id__station_id',
            'affectation_id__pompe_id__citerne_id__produit_id',
            'affectation_id__pompe_id__user_id',
            'affectation_id__pompe_id__user_id__profil_id',    
            'affectation_id__pompe_id__user_id__fonction_id',  
            'affectation_id__pompiste_id',
            'affectation_id__pompiste_id__profil_id',
            'affectation_id__pompiste_id__fonction_id',
            
        ]
        
        
