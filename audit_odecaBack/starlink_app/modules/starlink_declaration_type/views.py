from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclarationType
from .serialisers import J_StarlinkDeclarationTypeSerializer, I_StarlinkDeclarationTypeSerializer

class StarlinkDeclarationTypeFilter(filters.FilterSet):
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
        model = StarlinkDeclarationType
        fields = ['description', 'id_min', 'id_max', 'search']

class StarlinkDeclarationTypeAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationType.objects.all()
    serializer_class_read = J_StarlinkDeclarationTypeSerializer
    serializer_class_write = I_StarlinkDeclarationTypeSerializer
    filterset_class = StarlinkDeclarationTypeFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
