"""
    Author: Generated
    description: ViewSet pour l'historique des alertes météo
    Date: 2026-02-15
"""
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count, Q
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from cafe_app.utils import CustomPagination
from .history_models import MeteoAlertHistory
from .serialisers import MeteoAlertHistorySerializer


class MeteoAlertHistoryAPIView(viewsets.ModelViewSet):
    
    queryset = MeteoAlertHistory.objects.all().order_by('-created_at')
    serializer_class = MeteoAlertHistorySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination
    
    filterset_fields = [
        'indicator_measure_id',
        'province_id',
        'commune_id',
        'commune_id__PROVINCE_ID',
        'zone_id',
        'zone_id__COMMUNE_ID',
        'zone_id__COMMUNE_ID__PROVINCE_ID',
        'colline_id',
        'colline_id__ZONE_ID',
        'colline_id__ZONE_ID__COMMUNE_ID',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID',
        'admin_id',
        'admin_id__profil_id',
        'admin_id__fonction_id',
        'alert_id',
        'meteo_status_action_id',
        'indicator_type_source_id',
    ]

    permit_list_expands = [
        'indicator_measure_id',
        'province_id',
        'commune_id',
        'commune_id.PROVINCE_ID',
        'zone_id',
        'zone_id.COMMUNE_ID',
        'zone_id.COMMUNE_ID.PROVINCE_ID',
        'colline_id',
        'colline_id.ZONE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID',
        'colline_id.ZONE_ID.COMMUNE_ID.PROVINCE_ID',
        'admin_id',
        'admin_id.profil_id',
        'admin_id.fonction_id',
        'alert_id',
        'meteo_status_action_id',
        'indicator_type_source_id',
    ]

    search_fields = [
        'indicator_measure_id__quality',
        'province_id__PROVINCE_NAME',
        'province_id__OBJECTIF',
        'province_id__PROVINCE_LONGITUDE',
        'commune_id__COMMUNE_NAME',
        'commune_id__PROVINCE_ID__PROVINCE_NAME',
        'commune_id__PROVINCE_ID__OBJECTIF',
        'commune_id__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone_id__ZONE_NAME',
        'zone_id__COMMUNE_ID__COMMUNE_NAME',
        'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'zone_id__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'zone_id__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'zone_id__LATITUDE',
        'zone_id__LONGITUDE',
        'colline_id__COLLINE_NAME',
        'colline_id__ZONE_ID__ZONE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__COMMUNE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_NAME',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__OBJECTIF',
        'colline_id__ZONE_ID__COMMUNE_ID__PROVINCE_ID__PROVINCE_LONGITUDE',
        'colline_id__ZONE_ID__LATITUDE',
        'colline_id__ZONE_ID__LONGITUDE',
        'colline_id__LATITUDE',
        'colline_id__LONGITUDE',
        'admin_id__log_in',
        'admin_id__password',
        'admin_id__prenom',
        'admin_id__telephone',
        'admin_id__email_pro',
        'admin_id__profil_id__profil_descr',
        'admin_id__profil_id__code_societe',
        'admin_id__fonction_id__description',
        'admin_id__fonction_id__code_societe',
        'admin_id__code_societe',
        'admin_id__color',
        'alert_id__code',
        'alert_id__label',
        'level',
        'meteo_status_action_id__label',
        'indicator_type_source_id__label',
    ]
    
    ordering_fields = ['id', 'created_at', 'effective_from', 'effective_to', 'level']
    
    ordering = ['-created_at']
    
    def get_serializer_context(self):
        """Ajouter le contexte de la requête au serializer"""
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
    
    @action(detail=False, methods=['get'])
    def by_level(self, request):
        """Statistiques par niveau d'alerte"""
        level_stats = self.get_queryset().values('level').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'statistics': list(level_stats)
        })
    
    @action(detail=False, methods=['get'])
    def by_location(self, request):
        """Historique par localisation"""
        province_id = request.query_params.get('province_id')
        commune_id = request.query_params.get('commune_id')
        
        queryset = self.get_queryset()
        
        if province_id:
            queryset = queryset.filter(province_id=province_id)
        
        if commune_id:
            queryset = queryset.filter(commune_id=commune_id)
        
        location_stats = queryset.values('province_id', 'commune_id', 'level').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'locations': list(location_stats)
        })
    
    @action(detail=False, methods=['get'])
    def active_alerts(self, request):
        """Alertes actuellement actives (effective_to est null)"""
        active = self.get_queryset().filter(effective_to__isnull=True)
        
        serializer = self.get_serializer(active, many=True)
        
        return Response({
            'count': active.count(),
            'alerts': serializer.data
        })
    
    @action(detail=False, methods=['get'])
    def by_measure(self, request):
        """Historique pour une mesure spécifique"""
        measure_id = request.query_params.get('measure_id')
        
        if not measure_id:
            return Response({'error': 'measure_id est requis'}, status=400)
        
        history = self.get_queryset().filter(indicator_measure_id=measure_id)
        
        serializer = self.get_serializer(history, many=True)
        
        return Response({
            'measure_id': measure_id,
            'count': history.count(),
            'history': serializer.data
        })
    
    @action(detail=True, methods=['post'])
    def close_alert(self, request, pk=None):
        """Fermer une alerte en définissant effective_to"""
        from django.utils import timezone
        
        alert = self.get_object()
        alert.effective_to = timezone.now()
        alert.save()
        
        return Response({
            'id': alert.id,
            'closed': True,
            'effective_to': alert.effective_to,
            'message': 'Alerte fermée avec succès'
        })
