"""
Author: Generated
description: Filters for reponse_besoin
Date: 2026-02-17
"""

import django_filters
from .models import ReponseBesoin


class ReponseBesoinFilter(django_filters.FilterSet):
    """Filtres pour les réponses aux besoins"""
    
    # Filtres exacts
    id_remonte = django_filters.NumberFilter(field_name='id_remonte')
    id_besoin = django_filters.NumberFilter(field_name='id_besoin')
    
    # Filtres de date
    created_at_after = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at_before = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    
    # Filtre pour plusieurs besoins
    id_besoin_in = django_filters.BaseInFilter(field_name='id_besoin', lookup_expr='in')
    
    class Meta:
        model = ReponseBesoin
        fields = ['id_remonte', 'id_besoin']
