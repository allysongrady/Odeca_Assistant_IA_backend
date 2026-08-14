from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclarationImages
from .serialisers import (
    J_StarlinkDeclarationImagesSerializer,
    I_StarlinkDeclarationImagesSerializer,
)

class StarlinkDeclarationImagesFilter(filters.FilterSet):
    declaration_id = filters.NumberFilter(help_text="Filtrer par ID de déclaration")
    declaration_id_exact = filters.NumberFilter(field_name='declaration_id', lookup_expr='exact', help_text="ID de déclaration exact")
    image = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par image")
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(image__icontains=value) |
                Q(declaration_id__sujet__icontains=value)
            )
        return queryset

    class Meta:
        model = StarlinkDeclarationImages
        fields = ['declaration_id', 'declaration_id_exact', 'image', 'id_min', 'id_max', 'search']


class StarlinkDeclarationImagesAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationImages.objects.all()
    serializer_class_read = J_StarlinkDeclarationImagesSerializer
    serializer_class_write = I_StarlinkDeclarationImagesSerializer
    filterset_class = StarlinkDeclarationImagesFilter
    search_fields = ['image', 'declaration_id__sujet']
    ordering_fields = ['id', 'declaration_id']
    ordering = ['id']
    permit_list_expands = ['declaration_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

    def get_queryset(self):
        return super().get_queryset().select_related('declaration_id')
