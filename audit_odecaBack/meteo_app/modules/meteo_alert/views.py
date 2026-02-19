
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
    
    def _update_measure_status(self, alert, action_data, level=None):
       
        if alert.meteo_indicator_measure_id:
            from django.db import connection
            try:
                measure_id = alert.meteo_indicator_measure_id
                
                # Level 3 - Update
                if level == 3 and action_data == "update":
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'UPDATE meteo.meteo_indicator_measure SET pilier = %s, meteo_status_action_id = %s WHERE id = %s',
                            [4, 2, measure_id]
                        )
                        updated_count = cursor.rowcount
                    
                    print(f"Level 3 - Update: Mesure {measure_id} mise à jour avec pilier=4, meteo_status_action_id=2")
                    print(f"Nombre de mesures mises à jour: {updated_count}")
                    return
                
                # Level 3 - Rejeter
                elif level == 3 and action_data == "rejeter":
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'UPDATE meteo.meteo_indicator_measure SET pilier = %s, meteo_status_action_id = %s WHERE id = %s',
                            [3, 3, measure_id]
                        )
                        updated_count = cursor.rowcount
                    
                    print(f"Level 3 - Rejeter: Mesure {measure_id} mise à jour avec pilier=3, meteo_status_action_id=3")
                    print(f"Nombre de mesures mises à jour: {updated_count}")
                    return
                
                # Level 2 - Update
                elif level == 2 and action_data == "update":
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'UPDATE meteo.meteo_indicator_measure SET pilier = %s, meteo_status_action_id = %s WHERE id = %s',
                            [3, 2, measure_id]
                        )
                        updated_count = cursor.rowcount
                    
                    print(f"Level 2 - Update: Mesure {measure_id} mise à jour avec pilier=3, meteo_status_action_id=4")
                    print(f"Nombre de mesures mises à jour: {updated_count}")
                    return
                
                # Level 2 - Rejeter
                elif level == 2 and action_data == "rejeter":
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'UPDATE meteo.meteo_indicator_measure SET pilier = %s, meteo_status_action_id = %s WHERE id = %s',
                            [2, 3, measure_id]
                        )
                        updated_count = cursor.rowcount
                    
                    print(f"Level 2 - Rejeter: Mesure {measure_id} mise à jour avec pilier=1, meteo_status_action_id=5")
                    print(f"Nombre de mesures mises à jour: {updated_count}")
                    return
                
                # Level 1 - Nouvelle alerte validée
                elif action_data == "new alert":
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'UPDATE meteo.meteo_indicator_measure SET pilier = %s, meteo_status_action_id = %s WHERE id = %s',
                            [2, 2, measure_id]
                        )
                        updated_count = cursor.rowcount
                    
                    print(f"Nouvelle alerte: Mesure {measure_id} mise à jour avec pilier=2, meteo_status_action_id=2")
                    print(f"Nombre de mesures mises à jour: {updated_count}")
                    return
                
                # Level 1 - Alerte rejetée
                elif action_data == "rejeter":
                    with connection.cursor() as cursor:
                        cursor.execute(
                            'UPDATE meteo.meteo_indicator_measure SET pilier = %s, meteo_status_action_id = %s WHERE id = %s',
                            [1, 3, measure_id]
                        )
                        updated_count = cursor.rowcount
                    
                    print(f"Alerte rejetée: Mesure {measure_id} mise à jour avec pilier=1, meteo_status_action_id=3")
                    print(f"Nombre de mesures mises à jour: {updated_count}")
                    return
                
                else:
                    print(f"Valeur 'data' non reconnue: {action_data} (level={level}). Aucune mise à jour effectuée.")
                    
            except Exception as e:
                # Log l'erreur mais ne bloque pas la mise à jour de l'alerte
                print(f"Erreur lors de la mise à jour de la mesure: {e}")
                import traceback
                traceback.print_exc()
    
    @transaction.atomic
    def create(self, request, *args, **kwargs):
        """Surcharge pour mettre à jour la mesure lors de la création"""
        # Récupérer les champs 'data' et 'level' depuis request.data avant validation
        action_data = request.data.get('data', None)
        level = request.data.get('level', None)
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        # Sauvegarder l'alerte
        self.perform_create(serializer)
        
        # Récupérer l'instance créée
        instance = serializer.instance
        
        # Mettre à jour la mesure selon le champ 'data' et 'level'
        if action_data:
            print(f"DEBUG: action_data = {action_data}, level = {level}, measure_id = {instance.meteo_indicator_measure_id}")
            self._update_measure_status(instance, action_data, level)
        else:
            print(f"DEBUG: Aucun champ 'data' trouvé dans le payload")
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    @transaction.atomic
    def update(self, request, *args, **kwargs):
        """Surcharge pour mettre à jour la mesure quand le statut change"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        # Récupérer les champs 'data' et 'level' depuis request.data avant validation
        action_data = request.data.get('data', None)
        level = request.data.get('level', None)
        
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        
        # Sauvegarder l'alerte
        self.perform_update(serializer)
        
        # Mettre à jour la mesure selon le champ 'data' et 'level'
        if action_data:
            print(f"DEBUG: action_data = {action_data}, level = {level}, measure_id = {instance.meteo_indicator_measure_id}")
            self._update_measure_status(instance, action_data, level)
        else:
            print(f"DEBUG: Aucun champ 'data' trouvé dans le payload")
        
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
        Body: {"statut": 1, "data": "new alert" | "rejeter" | "update", "level": 1 | 2}
        """
        alert = self.get_object()
        new_status = request.data.get('statut')
        action_data = request.data.get('data')
        level = request.data.get('level')
        
        if new_status is None:
            return Response({'error': 'Le champ statut est requis'}, status=400)
        
        with transaction.atomic():
            alert.statut = new_status
            alert.save()
            
            # Mettre à jour la mesure selon le champ 'data' et 'level'
            if action_data:
                self._update_measure_status(alert, action_data, level)
        
        serializer = self.get_serializer(alert)
        return Response({
            'message': 'Statut mis à jour avec succès',
            'alert': serializer.data
        })
    
    @action(detail=False, methods=['post'], url_path='reject')
    def reject_alert(self, request):
        """
        Rejette une alerte
        POST /meteo/alerts/reject/
        Body: {"meteo_indicator_measure_id": 123}
        """
        measure_id = request.data.get('meteo_indicator_measure_id')
        
        if not measure_id:
            return Response({
                'error': 'Le champ meteo_indicator_measure_id est requis'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            with transaction.atomic():
                # Trouver l'alerte associée à cette mesure
                alert = MeteoAlert.objects.filter(
                    meteo_indicator_measure_id=measure_id
                ).first()
                
                if not alert:
                    return Response({
                        'error': f'Aucune alerte trouvée pour la mesure {measure_id}'
                    }, status=status.HTTP_404_NOT_FOUND)
                
                # Mettre à jour le statut de l'alerte à 3 (rejeté)
                alert.statut = 3
                alert.save()
                
                # Mettre à jour la mesure avec pilier=1 et meteo_status_action_id=4
                self._update_measure_status(alert, "rejeter")
                
                serializer = self.get_serializer(alert)
                return Response({
                    'message': 'Alerte rejetée avec succès',
                    'alert': serializer.data
                }, status=status.HTTP_200_OK)
                
        except Exception as e:
            return Response({
                'error': f'Erreur lors du rejet de l\'alerte: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)