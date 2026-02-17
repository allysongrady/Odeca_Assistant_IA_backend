"""
Author: Generated
description: Filters for remonte_pilier
Date: 2026-02-17
"""

import django_filters
from .models import RemontePilier


class RemontePilierFilter(django_filters.FilterSet):
    """Filtres pour les remontées pilier"""
    
    # Filtres exacts
    id_type = django_filters.NumberFilter(field_name='id_type')
    code_alerte = django_filters.NumberFilter(field_name='code_alerte')
    id_acteur = django_filters.NumberFilter(field_name='id_acteur')
    
    # Filtres de plage pour nombre
    nombre_min = django_filters.NumberFilter(field_name='nombre', lookup_expr='gte')
    nombre_max = django_filters.NumberFilter(field_name='nombre', lookup_expr='lte')
    
    # Filtres de date
    created_at_after = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='gte')
    created_at_before = django_filters.DateTimeFilter(field_name='created_at', lookup_expr='lte')
    
    # Filtre de recherche dans commentaire
    commentaire_contains = django_filters.CharFilter(field_name='commentaire', lookup_expr='icontains')
    
    class Meta:
        model = RemontePilier
        fields = [
            'id_type',
            'code_alerte',
            'id_acteur',
            'nombre',
        ]
