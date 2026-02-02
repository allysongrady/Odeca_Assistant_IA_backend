from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from .models import StarlinkAction
from .serialisers import J_StarlinkActionSerializer, I_StarlinkActionSerializer

class StarlinkActionFilter(filters.FilterSet):
    """Filtres pour les actions Starlink"""
    description = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description (insensible à la casse)")
    description_exact = filters.CharFilter(field_name='description', lookup_expr='exact', help_text="Description exacte")
    
    class Meta:
        model = StarlinkAction
        fields = ['description', 'description_exact']

class StarlinkActionAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    """ViewSet pour les actions Starlink avec CRUD complet"""
    queryset = StarlinkAction.objects.all()
    serializer_class_read = J_StarlinkActionSerializer
    serializer_class_write = I_StarlinkActionSerializer
    filterset_class = StarlinkActionFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']
    
    def get_queryset(self):
        """Optimisation des requêtes"""
        return super().get_queryset().order_by('id')