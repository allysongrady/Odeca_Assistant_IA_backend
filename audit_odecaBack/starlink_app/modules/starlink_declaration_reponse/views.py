from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclarationReponse
from .serialisers import J_StarlinkDeclarationReponseSerializer, I_StarlinkDeclarationReponseSerializer

class StarlinkDeclarationReponseFilter(filters.FilterSet):
    # Filtres de recherche
    reponse = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par réponse")
    
    # Filtres exacts
    declaration_id = filters.NumberFilter(help_text="Filtrer par ID de la déclaration")
    declaration_sujet = filters.CharFilter(
        field_name='declaration_id__sujet',
        lookup_expr='icontains',
        help_text="Recherche par sujet de la déclaration"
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
    
    date_reponse_min = filters.DateTimeFilter(field_name='date_reponse', lookup_expr='gte', help_text="Date de réponse minimum")
    date_reponse_max = filters.DateTimeFilter(field_name='date_reponse', lookup_expr='lte', help_text="Date de réponse maximum")
    
    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")
    
    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(reponse__icontains=value) |
                Q(declaration_id__sujet__icontains=value) |
                Q(declaration_id__commentaire__icontains=value) |
                Q(declaration_statut_id__description__icontains=value)
            )
        return queryset
    
    class Meta:
        model = StarlinkDeclarationReponse
        fields = [
            'reponse', 'declaration_id', 'declaration_sujet',
            'declaration_statut_id', 'declaration_statut_description',
            'id_min', 'id_max', 'date_reponse_min', 'date_reponse_max', 'search'
        ]

class StarlinkDeclarationReponseAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationReponse.objects.all()
    serializer_class_read = J_StarlinkDeclarationReponseSerializer
    serializer_class_write = I_StarlinkDeclarationReponseSerializer
    filterset_class = StarlinkDeclarationReponseFilter
    search_fields = [
        'reponse',
        'declaration_id__sujet',
        'declaration_id__commentaire',
        'declaration_statut_id__description'
    ]
    ordering_fields = ['id', 'date_reponse', 'declaration_id', 'declaration_statut_id']
    ordering = ['-date_reponse']
    permit_list_expands = [
        'declaration_id',
        'declaration_id.declaration_type_id',
        'declaration_id.declaration_statut_id',
        'declaration_statut_id',
    ]
    
    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write
    
    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related(
            'declaration_id',
            'declaration_id__declaration_type_id',
            'declaration_id__declaration_statut_id',
            'declaration_statut_id'
        )
