import django_filters
from .models import station_pompe_index_final


class station_pompe_index_finalFilter(django_filters.FilterSet):
    date_insertion_date = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date')
    date_insertion_min = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__gte')
    date_insertion_max = django_filters.DateFilter(field_name="date_insertion", lookup_expr='date__lte')

    class Meta:
        model = station_pompe_index_final
        fields = [
            "code_societe",
            'index_initial_id',
            'index_initial_id__user_id',
            'index_initial_id__user_id__profil_id',
            'index_initial_id__user_id__fonction_id',
            'index_initial_id__affectation_id',
            'index_initial_id__affectation_id__shift_id',
            'index_initial_id__affectation_id__pompe_id',
            'index_initial_id__affectation_id__pompe_id__citerne_id',
            'index_initial_id__affectation_id__pompe_id__citerne_id__station_id',
            'index_initial_id__affectation_id__pompe_id__citerne_id__produit_id',
            'index_initial_id__affectation_id__pompe_id__user_id',
            'index_initial_id__affectation_id__pompe_id__user_id__profil_id',    
            'index_initial_id__affectation_id__pompe_id__user_id__fonction_id',  
            'index_initial_id__affectation_id__pompiste_id',
            'index_initial_id__affectation_id__pompiste_id__profil_id',
            'index_initial_id__affectation_id__pompiste_id__fonction_id',        
            'user_id',
            'user_id__profil_id',
            'user_id__fonction_id',   
        ]
        
