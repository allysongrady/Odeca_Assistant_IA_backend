from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import source_energie
from .serialisers import J_source_energieSerializer, I_source_energieSerializer

class source_energieFilter(filters.FilterSet):
    # Filtres de recherche
    description = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description")
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    
 
    
    class Meta:
        model = source_energie
        fields = ['description', 'id_min', 'id_max']

class source_energieAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = source_energie.objects.all()
    serializer_class_read = J_source_energieSerializer
    serializer_class_write = I_source_energieSerializer
    filterset_class = source_energieFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
