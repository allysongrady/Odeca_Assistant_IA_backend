# views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from cafe_app.utils import CustomPagination
from .models import ews_alert
from .serializers import EwsAlertReadSerializer, EwsAlertWriteSerializer


class EwsAlertViewSet(viewsets.ModelViewSet):
    """
    CRUD complet pour les alertes EWS
    
    - Liste: GET /api/ews-alerts/
    - Détail: GET /api/ews-alerts/{id}/
    - Créer: POST /api/ews-alerts/
    - Modifier: PUT /api/ews-alerts/{id}/
    - Supprimer: DELETE /api/ews-alerts/{id}/
    """
    queryset = ews_alert.objects.select_related(
        'rule_id',
        'station_id', 
        'severity_id'
    ).all().order_by('-triggered_at')
    
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination
    
    # Filtres
    filterset_fields = [
        'rule_id',
        'station_id',
        'severity_id',
        'status'
    ]
    
    # Recherche
    search_fields = [
        'message',
        'station_id__nom',
        'severity_id__label'
    ]
    
    # Tri
    ordering_fields = [
        'alert_id',
        'triggered_at',
        'closed_at',
        'measured_value',
        'threshold_value',
        'status'
    ]
    
    def get_serializer_class(self):
        """Utilise un serializer différent pour lecture et écriture"""
        if self.action in ['create', 'update', 'partial_update']:
            return EwsAlertWriteSerializer
        return EwsAlertReadSerializer
    
    def destroy(self, request, *args, **kwargs):
        """Suppression avec message de confirmation"""
        instance = self.get_object()
        alert_id = instance.alert_id
        self.perform_destroy(instance)
        return Response({
            'status': 'success',
            'message': f'Alerte {alert_id} supprimée avec succès'
        }, status=status.HTTP_200_OK)
    
    # =====================================================
    #  ACTIONS PERSONNALISÉES
    # =====================================================
    
    @action(detail=False, methods=['get'], url_path='alertes-ouvertes')
    def alertes_ouvertes(self, request):
        """Récupérer toutes les alertes ouvertes"""
        queryset = self.get_queryset().filter(status='OPEN')
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['patch'], url_path='cloturer')
    def cloturer(self, request, pk=None):
        """Clôturer une alerte"""
        from django.utils import timezone
        
        alert = self.get_object()
        
        if alert.status == 'CLOSED':
            return Response({
                'status': 'error',
                'message': 'Alerte déjà clôturée'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        alert.status = 'CLOSED'
        alert.closed_at = timezone.now()
        alert.save()
        
        serializer = self.get_serializer(alert)
        return Response({
            'status': 'success',
            'message': f'Alerte {alert.alert_id} clôturée',
            'data': serializer.data
        })
    
    @action(detail=False, methods=['get'], url_path='par-station')
    def par_station(self, request):
        """Alertes groupées par station"""
        station_id = request.query_params.get('station_id')
        
        if station_id:
            queryset = self.get_queryset().filter(station_id=station_id)
        else:
            queryset = self.get_queryset()
        
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='statistiques')
    def statistiques(self, request):
        """Statistiques des alertes"""
        from django.db.models import Count
        
        total = self.get_queryset().count()
        ouvertes = self.get_queryset().filter(status='OPEN').count()
        fermees = self.get_queryset().filter(status='CLOSED').count()
        
        par_severite = self.get_queryset().values(
            'severity_id__label',
            'severity_id__color'
        ).annotate(count=Count('alert_id')).order_by('-count')
        
        return Response({
            'status': 'success',
            'total_alertes': total,
            'alertes_ouvertes': ouvertes,
            'alertes_fermees': fermees,
            'par_severite': list(par_severite)
        })