from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclarationSites
from .serialisers import (
    J_StarlinkDeclarationSitesSerializer,
    I_StarlinkDeclarationSitesSerializer,
)

class StarlinkDeclarationSitesFilter(filters.FilterSet):
    declaration_id = filters.NumberFilter(help_text="Filtrer par ID de déclaration")
    declaration_id_exact = filters.NumberFilter(field_name='declaration_id', lookup_expr='exact', help_text="ID de déclaration exact")
    site_id = filters.NumberFilter(help_text="Filtrer par ID du site")
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            query = queryset.filter(Q(declaration_id__sujet__icontains=value))
            if value.isdigit():
                query = query | queryset.filter(site_id=int(value))
            return query
        return queryset

    class Meta:
        model = StarlinkDeclarationSites
        fields = ['declaration_id', 'declaration_id_exact', 'site_id', 'id_min', 'id_max', 'search']


class StarlinkDeclarationSitesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationSites.objects.all().order_by('id')
    serializer_class_read = J_StarlinkDeclarationSitesSerializer
    serializer_class_write = I_StarlinkDeclarationSitesSerializer
    filterset_class = StarlinkDeclarationSitesFilter
    search_fields = ['site_id', 'declaration_id__sujet']
    ordering_fields = ['id', 'declaration_id', 'site_id']
    ordering = ['id']
    permit_list_expands = ['declaration_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

    def get_queryset(self):
        return super().get_queryset().select_related('declaration_id')
