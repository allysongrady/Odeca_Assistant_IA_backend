from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkDeclarationHistorique
from .serialisers import (
    J_StarlinkDeclarationHistoriqueSerializer,
    I_StarlinkDeclarationHistoriqueSerializer,
)

class StarlinkDeclarationHistoriqueFilter(filters.FilterSet):
    statut_id = filters.NumberFilter(help_text="Filtrer par ID de statut")
    declaration_id = filters.NumberFilter(help_text="Filtrer par ID de déclaration")
    user_id = filters.NumberFilter(help_text="Filtrer par ID d'utilisateur")
    commentaire = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par commentaire")
    date_insertion_min = filters.DateTimeFilter(field_name='date_insertion', lookup_expr='gte', help_text="Date d'insertion minimum")
    date_insertion_max = filters.DateTimeFilter(field_name='date_insertion', lookup_expr='lte', help_text="Date d'insertion maximum")
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale")

    def filter_search(self, queryset, name, value):
        if value:
            return queryset.filter(
                Q(commentaire__icontains=value) |
                Q(declaration_id__sujet__icontains=value) |
                Q(statut_id__description__icontains=value) |
                Q(user_id__nom__icontains=value) |
                Q(user_id__prenom__icontains=value)
            )
        return queryset

    class Meta:
        model = StarlinkDeclarationHistorique
        fields = [
            'statut_id', 'declaration_id', 'user_id', 'commentaire',
            'date_insertion_min', 'date_insertion_max',
            'id_min', 'id_max', 'search',
        ]


class StarlinkDeclarationHistoriqueAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkDeclarationHistorique.objects.all()
    serializer_class_read = J_StarlinkDeclarationHistoriqueSerializer
    serializer_class_write = I_StarlinkDeclarationHistoriqueSerializer
    filterset_class = StarlinkDeclarationHistoriqueFilter
    search_fields = ['commentaire', 'declaration_id__sujet', 'statut_id__description', 'user_id__nom', 'user_id__prenom']
    ordering_fields = ['id', 'date_insertion', 'statut_id', 'declaration_id', 'user_id']
    ordering = ['-date_insertion']
    permit_list_expands = ['statut_id', 'declaration_id', 'user_id']

    def get_serializer_class(self):
        if self.action in ['list', 'retrieve']:
            return self.serializer_class_read
        return self.serializer_class_write

    def get_queryset(self):
        return super().get_queryset().select_related('statut_id', 'declaration_id', 'user_id')
