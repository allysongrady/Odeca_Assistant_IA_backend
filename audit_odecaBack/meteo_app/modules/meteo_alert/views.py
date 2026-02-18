"""
    Author: franssen <franssen@mediabox.bi>
    description: API view for meteo_alert table
    Date: 2026-02-13
"""

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from cafe_app.utils import CustomPagination
from .models import MeteoAlert
from .serializers import InsertMeteoAlertSerializer, MeteoAlertSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db import transaction


class MeteoAlertAPIView(viewsets.ModelViewSet):
    queryset = MeteoAlert.objects.all().order_by('-id')
    serializer_class = MeteoAlertSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = ['id', 'code', 'label', 'statut', 'meteo_indicator_measure_id']
    search_fields = ['code', 'label', 'description']
    ordering_fields = ['id', 'code', 'label', 'created_at', 'statut']
    ordering = ['-id']
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return InsertMeteoAlertSerializer
        return MeteoAlertSerializer
    
    def _update_measure_status(self, alert, new_statut):
        """
        Met à jour le statut de la mesure selon la logique des piliers:
        
        Pilier 1:
        - Approuver: si meteo_status_action_id = 2, statut -> 2
        - Rejeter: si meteo_status_action_id = 1, statut -> 3
        
        Pilier 2:
        - Approuver: si meteo_status_action_id = 3, statut -> 2
        - Rejeter: si meteo_status_action_id = 2, statut -> 3
        
        Pilier 3:
        - Approuver: si meteo_status_action_id = 4, statut -> 2
        - Rejeter: si meteo_status_action_id = 3, statut -> 3
        """
        if alert.meteo_indicator_measure_id:
            from meteo_app.modules.meteo_indicator_measure.models import MeteoIndicatorMeasure
            try:
                measure_id = alert.meteo_indicator_measure_id
                
                # Récupérer la mesure pour obtenir le pilier et meteo_status_action_id actuels
                measure = MeteoIndicatorMeasure.objects.filter(id=measure_id).first()
                
                if not measure:
                    print(f"Mesure {measure_id} non trouvée!")
                    return
                
                current_pilier = measure.pilier
                current_status_action = measure.meteo_status_action_id
                
                print(f"Mesure {measure_id}: pilier={current_pilier}, meteo_status_action_id={current_status_action}, nouveau statut alerte={new_statut}")
                
                # Déterminer le nouveau meteo_status_action_id selon la logique des piliers
                new_status_action = current_status_action
                
                # Pilier 1
                if current_pilier == 1:
                    if new_statut == 2 and current_status_action == 2:  # Approuver
                        new_status_action = 2
                        print(f"Pilier 1 - Approuvé: meteo_status_action_id reste à 2")
                    elif new_statut == 3 and current_status_action == 1:  # Rejeter
                        new_status_action = 1
                        print(f"Pilier 1 - Rejeté: meteo_status_action_id reste à 1")
                
                # Pilier 2
                elif current_pilier == 2:
                    if new_statut == 2 and current_status_action == 3:  # Approuver
                        new_status_action = 3
                        print(f"Pilier 2 - Approuvé: meteo_status_action_id reste à 3")
                    elif new_statut == 3 and current_status_action == 2:  # Rejeter
                        new_status_action = 2
                        print(f"Pilier 2 - Rejeté: meteo_status_action_id reste à 2")
                
                # Pilier 3
                elif current_pilier == 3:
                    if new_statut == 2 and current_status_action == 4:  # Approuver
                        new_status_action = 4
                        print(f"Pilier 3 - Approuvé: meteo_status_action_id reste à 4")
                    elif new_statut == 3 and current_status_action == 3:  # Rejeter
                        new_status_action = 3
                        print(f"Pilier 3 - Rejeté: meteo_status_action_id reste à 3")
                
                # Mettre à jour la mesure
                updated_count = MeteoIndicatorMeasure.objects.filter(
                    id=measure_id
                ).update(meteo_status_action_id=new_status_action)
                
                print(f"Nombre de mesures mises à jour: {updated_count}")
                
                # Vérifier la mise à jour
                measure.refresh_from_db()
                print(f"Mesure après update: pilier={measure.pilier}, meteo_status_action_id={measure.meteo_status_action_id}")
                    
            except Exception as e:
                # Log l'erreur mais ne bloque pas la mise à jour de l'alerte
                print(f"Erreur lors de la mise à jour de la mesure: {e}")
                import traceback
                traceback.print_exc()
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        """Surcharge pour mettre à jour la mesure lors de la création"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Sauvegarder l'alerte
        self.perform_create(serializer)
        
        # Récupérer l'instance créée
        instance = serializer.instance
        
        # Mettre à jour la mesure avec le statut de l'alerte
        if hasattr(instance, 'statut'):
            self._update_measure_status(instance, instance.statut)
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    @transaction.atomic
    def update(self, request, *args, **kwargs):
        """Surcharge pour mettre à jour la mesure quand le statut change"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        
        new_statut = serializer.validated_data.get('statut', instance.statut)
        
        # Sauvegarder l'alerte
        self.perform_update(serializer)
        
        # Mettre à jour la mesure sans condition
        self._update_measure_status(instance, new_statut)
        
        if getattr(instance, '_prefetched_objects_cache', None):
            instance._prefetched_objects_cache = {}
        
        return Response(serializer.data)
    
    @transaction.atomic
    def partial_update(self, request, *args, **kwargs):
        """Surcharge pour gérer les mises à jour partielles"""
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)
    
    @action(detail=False, methods=['get'], url_path='by-status')
    def by_status(self, request):
        """
        Filtre les alertes par statut
        GET /meteo/alerts/by-status/?statut=0
        """
        statut = request.query_params.get('statut')
        if statut is None:
            return Response({'error': 'Le paramètre statut est requis'}, status=400)
        
        queryset = self.get_queryset().filter(statut=statut)
        page = self.paginate_queryset(queryset)
        
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='by-measure')
    def by_measure(self, request):
        """
        Récupère toutes les alertes pour une mesure donnée
        GET /meteo/alerts/by-measure/?measure_id=123
        """
        measure_id = request.query_params.get('measure_id')
        if not measure_id:
            return Response({'error': 'Le paramètre measure_id est requis'}, status=400)
        
        queryset = self.get_queryset().filter(meteo_indicator_measure_id=measure_id)
        serializer = self.get_serializer(queryset, many=True)
        
        return Response({
            'measure_id': measure_id,
            'count': queryset.count(),
            'alerts': serializer.data
        })
    
    @action(detail=True, methods=['post'], url_path='update-status')
    def update_status(self, request, pk=None):
        """
        Met à jour le statut d'une alerte
        POST /meteo/alerts/{id}/update-status/
        Body: {"statut": 1}
        """
        alert = self.get_object()
        new_status = request.data.get('statut')
        
        if new_status is None:
            return Response({'error': 'Le champ statut est requis'}, status=400)
        
        with transaction.atomic():
            alert.statut = new_status
            alert.save()
            
            # Mettre à jour la mesure sans condition
            self._update_measure_status(alert, new_status)
        
        serializer = self.get_serializer(alert)
        return Response({
            'message': 'Statut mis à jour avec succès',
            'alert': serializer.data
        })