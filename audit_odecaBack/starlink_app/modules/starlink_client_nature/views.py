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
    
    Endpoints disponibles:
    - GET /starlink_client_nature/ : Liste toutes les natures
    - POST /starlink_client_nature/ : Crée une nouvelle nature
    - GET /starlink_client_nature/{id}/ : Récupère une nature spécifique
    - PUT /starlink_client_nature/{id}/ : Met à jour une nature complètement
    - PATCH /starlink_client_nature/{id}/ : Met à jour une nature partiellement
    - DELETE /starlink_client_nature/{id}/ : Supprime une nature
    - GET /starlink_client_nature/stats/ : Statistiques des natures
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
    
    def get_queryset(self):
        """
        Personnalise le queryset si nécessaire
        """
        queryset = super().get_queryset()
        
        # Filtrer les natures avec description non vide si demandé
        exclude_empty = self.request.query_params.get('exclude_empty', None)
        if exclude_empty and exclude_empty.lower() in ['true', '1', 'yes']:
            queryset = queryset.exclude(description__isnull=True).exclude(description__exact='')
        
        return queryset
    
    def perform_create(self, serializer):
        """
        Actions à effectuer lors de la création
        """
        instance = serializer.save()
        # Log de création si nécessaire
        # logger.info(f"Nature client créée: {instance.id} - {instance.description}")
    
    def perform_update(self, serializer):
        """
        Actions à effectuer lors de la mise à jour
        """
        instance = serializer.save()
        # Log de mise à jour si nécessaire
        # logger.info(f"Nature client mise à jour: {instance.id} - {instance.description}")
    
    def perform_destroy(self, instance):
        """
        Actions à effectuer avant la suppression
        """
        # Vérifier s'il y a des clients liés (si nécessaire)
        # if hasattr(instance, 'starlinkclient_set') and instance.starlinkclient_set.exists():
        #     raise ValidationError("Impossible de supprimer cette nature car elle est utilisée par des clients")
        
        # Log de suppression si nécessaire
        # logger.info(f"Nature client supprimée: {instance.id} - {instance.description}")
        super().perform_destroy(instance)
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Endpoint pour obtenir des statistiques sur les natures de clients
        GET /starlink_client_nature/stats/
        """
        queryset = self.get_queryset()
        
        stats = {
            'total_natures': queryset.count(),
            'natures_with_description': queryset.exclude(
                description__isnull=True
            ).exclude(description__exact='').count(),
            'natures_without_description': queryset.filter(
                description__isnull=True
            ).count() + queryset.filter(description__exact='').count(),
        }
        
        # Ajouter les 5 natures les plus récentes
        recent_natures = queryset.order_by('-id')[:5]
        stats['recent_natures'] = StarlinkClientNatureSerializer(
            recent_natures, 
            many=True
        ).data
        
        return Response({
            'status': 'success',
            'message': 'Statistiques des natures de clients récupérées avec succès',
            'data': stats
        }, status=status.HTTP_200_OK)
    
    @action(detail=False, methods=['post'])
    def bulk_create(self, request):
        """
        Endpoint pour créer plusieurs natures en une fois
        POST /starlink_client_nature/bulk_create/
        
        Body: {
            "natures": [
                {"description": "Nature 1"},
                {"description": "Nature 2"}
            ]
        }
        """
        natures_data = request.data.get('natures', [])
        
        if not natures_data or not isinstance(natures_data, list):
            return Response({
                'status': 'error',
                'message': 'Le champ "natures" doit être une liste non vide'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        created_natures = []
        errors = []
        
        for i, nature_data in enumerate(natures_data):
            serializer = InsertStarlinkClientNatureSerializer(data=nature_data)
            if serializer.is_valid():
                nature = serializer.save()
                created_natures.append(nature)
            else:
                errors.append({
                    'index': i,
                    'data': nature_data,
                    'errors': serializer.errors
                })
        
        response_data = {
            'status': 'success' if not errors else 'partial_success',
            'message': f'{len(created_natures)} nature(s) créée(s) avec succès',
            'created_count': len(created_natures),
            'error_count': len(errors),
            'created_natures': StarlinkClientNatureSerializer(created_natures, many=True).data
        }
        
        if errors:
            response_data['errors'] = errors
        
        return Response(response_data, status=status.HTTP_201_CREATED)