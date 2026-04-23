from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclarationCategorie
from .serialisers import J_StarlinkDeclarationCategorieSerializer, I_StarlinkDeclarationCategorieSerializer


class StarlinkDeclarationCategorieFilter(filters.FilterSet):
    # Filtres de recherche
    nom_categorie = filters.CharFilter(
        lookup_expr='icontains',
        help_text="Recherche par nom de catégorie (insensible à la casse)"
    )
    nom_categorie_exact = filters.CharFilter(
        field_name='nom_categorie',
        lookup_expr='exact',
        help_text="Nom de catégorie exact"
    )

    # Filtres sur la relation type
    type_id = filters.NumberFilter(
        help_text="Filtrer par ID du type de déclaration"
    )
    type_description = filters.CharFilter(
        field_name='type_id__description',
        lookup_expr='icontains',
        help_text="Recherche par description du type"
    )

    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")

    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(nom_categorie__icontains=value) |
                Q(type_id__description__icontains=value)
            )
        return queryset

    class Meta:
        model = StarlinkDeclarationCategorie
        fields = [
            'nom_categorie', 'nom_categorie_exact',
            'type_id', 'type_description',
            'id_min', 'id_max', 'search',
        ]


class StarlinkDeclarationCategorieAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationCategorie.objects.all()
    serializer_class_read = J_StarlinkDeclarationCategorieSerializer
    serializer_class_write = I_StarlinkDeclarationCategorieSerializer
    filterset_class = StarlinkDeclarationCategorieFilter
    search_fields = ['nom_categorie', 'type_id__description']
    ordering_fields = ['id', 'nom_categorie', 'type_id']
    ordering = ['id']
    permit_list_expands = ['type_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

    def get_queryset(self):
        return super().get_queryset().select_related('type_id')
