from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclaration
from .serialisers import J_StarlinkDeclarationSerializer, I_StarlinkDeclarationSerializer

class StarlinkDeclarationFilter(filters.FilterSet):
    # Filtres de recherche
    sujet = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par sujet")
    commentaire = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par commentaire")
    
    # Filtres exacts
    declaration_type_id = filters.NumberFilter(help_text="Filtrer par ID du type de déclaration")
    declaration_type_description = filters.CharFilter(
        field_name='declaration_type_id__description',
        lookup_expr='icontains',
        help_text="Recherche par description du type"
    )
    
    declaration_statut_id = filters.NumberFilter(help_text="Filtrer par ID du statut")
    declaration_statut_description = filters.CharFilter(
        field_name='declaration_statut_id__description',
        lookup_expr='icontains',
        help_text="Recherche par description du statut"
    )
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    
    date_creation_min = filters.DateTimeFilter(field_name='date_creation', lookup_expr='gte', help_text="Date de création minimum")
    date_creation_max = filters.DateTimeFilter(field_name='date_creation', lookup_expr='lte', help_text="Date de création maximum")
    
    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")
    
    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(sujet__icontains=value) |
                Q(commentaire__icontains=value) |
                Q(declaration_type_id__description__icontains=value) |
                Q(declaration_statut_id__description__icontains=value)
            )
        return queryset
    
    class Meta:
        model = StarlinkDeclaration
        fields = [
            'sujet', 'commentaire', 'declaration_type_id', 'declaration_type_description',
            'declaration_statut_id', 'declaration_statut_description',
            'id_min', 'id_max', 'date_creation_min', 'date_creation_max', 'search'
        ]

class StarlinkDeclarationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclaration.objects.all()
    serializer_class_read = J_StarlinkDeclarationSerializer
    serializer_class_write = I_StarlinkDeclarationSerializer
    filterset_class = StarlinkDeclarationFilter
    search_fields = [
        'sujet', 'commentaire',
        'declaration_type_id__description',
        'declaration_statut_id__description'
    ]
    ordering_fields = ['id', 'sujet', 'date_creation', 'declaration_type_id', 'declaration_statut_id']
    ordering = ['-date_creation']
    permit_list_expands = [
        'declaration_type_id',
        'declaration_statut_id',
    ]
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
    
    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related('declaration_type_id', 'declaration_statut_id')
