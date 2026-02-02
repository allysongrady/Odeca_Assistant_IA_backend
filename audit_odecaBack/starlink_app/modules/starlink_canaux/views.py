from rest_framework import viewsets
from rest_flex_fields.views import FlexFieldsModelViewSet
from gestionUtilisateur.utils import DynamicExpandMixin
from django_filters import rest_framework as filters
from .models import StarlinkCanaux
from .serialisers import J_StarlinkCanauxSerializer, I_StarlinkCanauxSerializer

class StarlinkCanauxFilter(filters.FilterSet):
    """Filtres pour les canaux Starlink"""
    description = filters.CharFilter(lookup_expr='icontains', help_text="Recherche par description (insensible à la casse)")
    description_exact = filters.CharFilter(field_name='description', lookup_expr='exact', help_text="Description exacte")
    
    class Meta:
        model = StarlinkCanaux
        fields = ['description', 'description_exact']

class StarlinkCanauxAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    """ViewSet pour les canaux Starlink avec CRUD complet"""
    queryset = StarlinkCanaux.objects.all()
    serializer_class_read = J_StarlinkCanauxSerializer
    serializer_class_write = I_StarlinkCanauxSerializer
    filterset_class = StarlinkCanauxFilter
    search_fields = ['description']
    ordering_fields = ['id', 'description']
    ordering = ['id']
    
    def get_queryset(self):
        """Optimisation des requêtes"""
        return super().get_queryset().order_by('id')