from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import site_status
from .serialisers import J_site_statusSerializer, I_site_statusSerializer

class site_statusFilter(filters.FilterSet):
    # Filtres de recherche
    description = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description")
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    
    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")
    
    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(Q(description__icontains=value))
        return queryset
    
    class Meta:
        model = site_status
        fields = ['description', 'id_min', 'id_max', 'search']

class site_statusAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = site_status.objects.all()
    serializer_class_read = J_site_statusSerializer
    serializer_class_write = I_site_statusSerializer
    filterset_class = site_statusFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
