from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclarationService
from .serialisers import (
    J_StarlinkDeclarationServiceSerializer,
    I_StarlinkDeclarationServiceSerializer,
)

class StarlinkDeclarationServiceFilter(filters.FilterSet):
    description = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description")
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(Q(description__icontains=value))
        return queryset

    class Meta:
        model = StarlinkDeclarationService
        fields = ['description', 'id_min', 'id_max', 'search']


class StarlinkDeclarationServiceAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationService.objects.all().order_by('description')
    serializer_class_read = J_StarlinkDeclarationServiceSerializer
    serializer_class_write = I_StarlinkDeclarationServiceSerializer
    filterset_class = StarlinkDeclarationServiceFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
