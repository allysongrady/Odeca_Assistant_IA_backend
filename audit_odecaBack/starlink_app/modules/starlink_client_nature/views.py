from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from cafe_app.utils import CustomPagination
from .models import StarlinkClientNature
from .serialisers import StarlinkClientNatureSerializer, InsertStarlinkClientNatureSerializer
from .filters import StarlinkClientNatureFilter


class StarlinkClientNatureAPIView(FlexFieldsModelViewSet):
    """
    ViewSet pour la gestion CRUD des natures de clients Starlink
    """
    
    queryset = StarlinkClientNature.objects.all().order_by('id')
    serializer_class = StarlinkClientNatureSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = StarlinkClientNatureFilter
    pagination_class = CustomPagination
    
    # Champs de recherche
    search_fields = ['description']
    
    # Champs de tri
    ordering_fields = ['id', 'description']
    ordering = ['id']
    
    def get_serializer_class(self):
        """
        Retourne le serializer approprié selon l'action
        """
        if self.action in ['create', 'update', 'partial_update']:
            return InsertStarlinkClientNatureSerializer
        return StarlinkClientNatureSerializer
    
