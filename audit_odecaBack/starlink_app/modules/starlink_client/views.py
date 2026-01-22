from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from django.db.models import Q
from .models import StarlinkClient
from .serialisers import StarlinkClientSerializer, StarlinkClientCreateUpdateSerializer

class StarlinkClientFilter(filters.FilterSet):
    # Filtres de recherche
    nom = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par nom (insensible à la casse)")
    email = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par email (insensible à la casse)")
    telephone = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par téléphone (insensible à la casse)")
    
    # Filtres exacts
    type_client = filters.NumberFilter(help_text="Filtrer par ID du type de client")
    type_client_description = filters.CharFilter(
        field_name='type_client__description', 
        lookup_expr='icontains',
        help_text="Recherche par description du type de client"
    )
    
    # Filtres de plage
    id_min = filters.NumberFilter(field_name='id', lookup_expr='gte', help_text="ID minimum")
    id_max = filters.NumberFilter(field_name='id', lookup_expr='lte', help_text="ID maximum")
    
    # Filtre de recherche globale
    search = filters.CharFilter(method='filter_search', help_text="Recherche globale dans nom, email, téléphone")
    
    def filter_search(self, queryset, name, value):
        """Recherche globale dans plusieurs champs"""
        if value:
            return queryset.filter(
                Q(nom__icontains=value) |
                Q(email__icontains=value) |
                Q(telephone__icontains=value) |
                Q(type_client__description__icontains=value)
            )
        return queryset
    
    class Meta:
        model = StarlinkClient
        fields = ['nom', 'email', 'telephone', 'type_client', 'type_client_description', 'id_min', 'id_max', 'search']

class StarlinkClientAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = StarlinkClient.objects.all()
    serializer_class = StarlinkClientSerializer
    filterset_class = StarlinkClientFilter
    search_fields = ['nom', 'email', 'telephone', 'type_client__description']
    ordering_fields = ['id', 'nom', 'email', 'telephone', 'type_client']
    ordering = ['id']
    
    # Liste des champs expandables
    expand_fields = ['type_client', 'type_client_details']
    
    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.select_related('type_client').order_by('id')
    
    def get_serializer_class(self):
        """Utiliser différents serializers selon l'action"""
        if self.action in ['create', 'update', 'partial_update']:
            return StarlinkClientCreateUpdateSerializer
        return StarlinkClientSerializer