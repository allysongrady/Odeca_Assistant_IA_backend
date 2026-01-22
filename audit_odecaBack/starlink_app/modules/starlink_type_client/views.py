from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Count
from .models import StarlinkTypeClient
from .serialisers import J_StarlinkTypeClientSerializer, I_StarlinkTypeClientSerializer

class StarlinkTypeClientFilter(filters.FilterSet):
    description = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description (insensible à la casse)")
    description_exact = filters.CharFilter(field_name='description', lookup_expr='exact', help_text="Description exacte")
    
    # Filtres sur le nombre de clients
    has_clients = filters.BooleanFilter(method='filter_has_clients', help_text="Filtrer les types qui ont des clients (true/false)")
    
    def filter_has_clients(self, queryset, name, value):
        """Filtrer selon si le type a des clients ou non"""
        if value is True:
            return queryset.annotate(clients_count=Count('starlinkclient')).filter(clients_count__gt=0)
        elif value is False:
            return queryset.annotate(clients_count=Count('starlinkclient')).filter(clients_count=0)
        return queryset
    
    class Meta:
        model = StarlinkTypeClient
        fields = ['description', 'description_exact', 'has_clients']

class StarlinkTypeClientAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkTypeClient.objects.all()
    serializer_class_read = J_StarlinkTypeClientSerializer
    serializer_class_write = I_StarlinkTypeClientSerializer
    filterset_class = StarlinkTypeClientFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']
    permit_list_expands = [
        'clients',
    ]
    
    def get_queryset(self):
        queryset = super().get_queryset()
        # Précharger le nombre de clients pour optimiser les performances
        return queryset.prefetch_related('starlinkclient_set').order_by('id')