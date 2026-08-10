from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import type_bailleur
from .serialisers import J_type_bailleurSerializer, I_type_bailleurSerializer

class type_bailleurFilter(filters.FilterSet):
    # Filtres de recherche
    code = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description")
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")

    class Meta:
        model = type_bailleur
        fields = ['code', 'id_min', 'id_max']

class type_bailleurAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = type_bailleur.objects.all()
    serializer_class_read = J_type_bailleurSerializer
    serializer_class_write = I_type_bailleurSerializer
    filterset_class = type_bailleurFilter
    search_fields = ['code']
    ordering_fields = ['id', 'code']
    ordering = ['id']
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
