from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import site_type
from .serialisers import J_site_typeSerializer, I_site_typeSerializer

class site_typeFilter(filters.FilterSet):
    # Filtres de recherche
    description = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description")
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    
 
    
    class Meta:
        model = site_type
        fields = ['description', 'id_min', 'id_max']

class site_typeAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = site_type.objects.all()
    serializer_class_read = J_site_typeSerializer
    serializer_class_write = I_site_typeSerializer
    filterset_class = site_typeFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
