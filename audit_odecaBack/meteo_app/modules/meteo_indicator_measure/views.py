"""
    Author: Generated
    description: Viewset pour les mesures d'indicateurs météo
    Date: 2026-02-15
"""
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Avg, Sum, Q, Max, Min
from django.utils import timezone
from datetime import timedelta
from cafe_app.utils import CustomPagination
from .models import MeteoIndicatorMeasure
from .serialisers import (
    MeteoIndicatorMeasureSerializer,
    InsertMeteoIndicatorMeasureSerializer,
    MeteoIndicatorMeasureSummarySerializer
)
from .filters import MeteoIndicatorMeasureFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .services import MeteoMeasureService


def get_user_id(request):
    """
    Récupère l'ID de l'utilisateur de manière sécurisée
    Compatible avec différents types de modèles utilisateur
    """
    if not hasattr(request, 'user') or not request.user.is_authenticated:
        return None
    
    # Essayer différents attributs pour l'ID utilisateur
    return getattr(request.user, 'id', None) or \
           getattr(request.user, 'pk', None) or \
           getattr(request.user, 'user_id', None) or \
           getattr(request.user, 'admin_id', None)


class MeteoIndicatorMeasureAPIView(viewsets.ModelViewSet):
    
    queryset = MeteoIndicatorMeasure.objects.all().order_by('-measured_at')
    serializer_class = MeteoIndicatorMeasureSerializer
    filterset_class = MeteoIndicatorMeasureFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    search_fields = [
        'observername',
        'observerorg',
        'meteocomment',
        'hydrocomment',
        'impactcomment',
        'quality',
        'deviceid',
    ]

    ordering_fields = [
        'id',
        'measured_at',
        'created_at',
        'rain1hmm',
        'rain3hmm',
        'householdsaffected',
        'peopledisplaced',
    ]

    ordering = ['-measured_at']

    def get_serializer_class(self):
        """Sélectionner le serializer approprié selon l'action"""
        if self.action in ['create', 'update', 'partial_update']:
            return InsertMeteoIndicatorMeasureSerializer
        return MeteoIndicatorMeasureSerializer
    
    def perform_create(self, serializer):
        """Créer une mesure et gérer les dépendances"""
        measure = serializer.save()
        
        # Créer l'historique d'alerte initial
        user_id = get_user_id(self.request)
        
        MeteoMeasureService.create_alert_history(
            measure=measure,
            comment="Création initiale de la mesure",
            admin_id=user_id
        )
        
        # Évaluer les règles
        MeteoMeasureService.evaluate_rules_for_measure(measure)
    
    def perform_update(self, serializer):
        """Mettre à jour une mesure et gérer les dépendances"""
        import logging
        logger = logging.getLogger(__name__)
        
        # Récupérer l'instance avant modification pour comparer
        instance = self.get_object()
        old_level = MeteoMeasureService.determine_alert_level(instance)
        old_status = instance.meteo_status_action_id
        
        logger.info(f"[UPDATE] Mesure ID={instance.id}, ancien statut={old_status}")
        
        # Sauvegarder les modifications
        measure = serializer.save()
        
        # Calculer le nouveau niveau après modification
        new_level = MeteoMeasureService.determine_alert_level(measure)
        new_status = measure.meteo_status_action_id
        
        logger.info(f"[UPDATE] Nouveau statut={new_status}")
        
        # Récupérer l'ID utilisateur
        user_id = get_user_id(self.request)
        
        # Créer l'historique si le niveau a changé
        if old_level != new_level:
            logger.info(f"[UPDATE] Niveau changé: {old_level} → {new_level}")
            MeteoMeasureService.create_alert_history(
                measure=measure,
                comment=f"Mise à jour: niveau d'alerte changé de {old_level} à {new_level}",
                admin_id=user_id
            )
        
        # Si le statut passe à 2 (validé), créer l'historique et évaluer les règles
        if new_status == 2 and old_status != 2:
            logger.info(f"[UPDATE] Statut passe à 2 → Évaluation des règles")
            # Créer l'historique pour la validation
            MeteoMeasureService.create_alert_history(
                measure=measure,
                comment="Mesure validée - Statut changé à 2",
                admin_id=user_id
            )
            
            # Évaluer les règles (insère dans meteo_rule_result)
            MeteoMeasureService.evaluate_rules_for_measure(measure)
        elif new_status == 2:
            # Si déjà validé mais mis à jour, réévaluer les règles
            logger.info(f"[UPDATE] Statut déjà à 2 → Réévaluation des règles")
            MeteoMeasureService.evaluate_rules_for_measure(measure)

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Statistiques globales sur les mesures"""
        queryset = self.filter_queryset(self.get_queryset())
        
        stats = queryset.aggregate(
            total_measures=Count('id'),
            avg_rain_1h=Avg('rain1hmm'),
            avg_rain_3h=Avg('rain3hmm'),
            max_rain_1h=Max('rain1hmm'),
            max_rain_3h=Max('rain3hmm'),
            total_households_affected=Sum('householdsaffected'),
            total_people_displaced=Sum('peopledisplaced'),
            total_injured=Sum('injured'),
            total_deaths=Sum('deaths'),
            validated_count=Count('id', filter=Q(localauthorityvalidated=True)),
            with_photos=Count('id', filter=Q(photo1__isnull=False) | Q(photo2__isnull=False)),
        )
        
        # Statistiques par qualité
        quality_stats = queryset.values('quality').annotate(
            count=Count('id')
        ).order_by('-count')
        
        # Statistiques par province
        province_stats = queryset.values('province_id').annotate(
            count=Count('id'),
            avg_rain=Avg('rain1hmm')
        ).order_by('-count')[:10]
        
        return Response({
            'global_statistics': stats,
            'by_quality': list(quality_stats),
            'top_provinces': list(province_stats),
            'period': {
                'first_measure': queryset.aggregate(Min('measured_at'))['measured_at__min'],
                'last_measure': queryset.aggregate(Max('measured_at'))['measured_at__max'],
            }
        })

    @action(detail=False, methods=['get'])
    def by_location(self, request):
        """Mesures groupées par localisation"""
        province_id = request.query_params.get('province_id')
        commune_id = request.query_params.get('commune_id')
        
        queryset = self.filter_queryset(self.get_queryset())
        
        if province_id:
            queryset = queryset.filter(province_id=province_id)
        
        if commune_id:
            queryset = queryset.filter(commune_id=commune_id)
        
        # Grouper par commune
        location_stats = queryset.values('province_id', 'commune_id').annotate(
            measure_count=Count('id'),
            avg_rain_1h=Avg('rain1hmm'),
            avg_rain_3h=Avg('rain3hmm'),
            total_affected=Sum('householdsaffected'),
            latest_measure=Max('measured_at')
        ).order_by('-measure_count')
        
        return Response({
            'locations': list(location_stats),
            'total_locations': location_stats.count()
        })

    @action(detail=False, methods=['get'])
    def recent(self, request):
        """Mesures récentes (dernières 24h par défaut)"""
        hours = int(request.query_params.get('hours', 24))
        time_threshold = timezone.now() - timedelta(hours=hours)
        
        recent_measures = self.get_queryset().filter(
            measured_at__gte=time_threshold
        ).order_by('-measured_at')
        
        serializer = MeteoIndicatorMeasureSummarySerializer(recent_measures, many=True)
        
        return Response({
            'period': f'{hours} dernières heures',
            'count': recent_measures.count(),
            'measures': serializer.data
        })

    @action(detail=False, methods=['get'])
    def rain_summary(self, request):
        """Résumé des précipitations"""
        days = int(request.query_params.get('days', 7))
        start_date = timezone.now() - timedelta(days=days)
        
        queryset = self.get_queryset().filter(measured_at__gte=start_date)
        
        rain_stats = queryset.aggregate(
            total_measures=Count('id'),
            avg_rain_1h=Avg('rain1hmm'),
            max_rain_1h=Max('rain1hmm'),
            min_rain_1h=Min('rain1hmm'),
            avg_rain_3h=Avg('rain3hmm'),
            max_rain_3h=Max('rain3hmm'),
            min_rain_3h=Min('rain3hmm'),
        )
        
        # Distribution par intensité
        intensity_1h = queryset.values('rain1hintensity').annotate(
            count=Count('id')
        ).order_by('-count')
        
        intensity_3h = queryset.values('rain3hintensity').annotate(
            count=Count('id')
        ).order_by('-count')
        
        return Response({
            'period': f'{days} derniers jours',
            'statistics': rain_stats,
            'intensity_distribution_1h': list(intensity_1h),
            'intensity_distribution_3h': list(intensity_3h),
        })

    @action(detail=False, methods=['get'])
    def impact_summary(self, request):
        """Résumé des impacts humanitaires"""
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now() - timedelta(days=days)
        
        queryset = self.get_queryset().filter(measured_at__gte=start_date)
        
        impact_stats = queryset.aggregate(
            total_measures=Count('id'),
            total_households=Sum('householdsaffected'),
            total_displaced=Sum('peopledisplaced'),
            total_injured=Sum('injured'),
            total_deaths=Sum('deaths'),
            measures_with_impact=Count('id', filter=Q(
                householdsaffected__gt=0
            ) | Q(
                peopledisplaced__gt=0
            ) | Q(
                injured__gt=0
            ) | Q(
                deaths__gt=0
            )),
            water_reached_houses=Count('id', filter=Q(waterreacheshouses=True)),
            roads_cut=Count('id', filter=Q(roadcut=True)),
        )
        
        # Top communes affectées
        top_affected = queryset.filter(
            householdsaffected__gt=0
        ).values('commune_id', 'province_id').annotate(
            total_affected=Sum('householdsaffected'),
            total_displaced=Sum('peopledisplaced'),
            incident_count=Count('id')
        ).order_by('-total_affected')[:10]
        
        return Response({
            'period': f'{days} derniers jours',
            'impact_statistics': impact_stats,
            'most_affected_communes': list(top_affected),
        })

    @action(detail=True, methods=['get'])
    def full_details(self, request, pk=None):
        """Détails complets d'une mesure avec toutes les informations"""
        measure = self.get_object()
        serializer = self.get_serializer(measure)
        
        # Informations supplémentaires
        related_measures = MeteoIndicatorMeasure.objects.filter(
            indicator_id=measure.indicator_id,
            measured_at__gte=measure.measured_at - timedelta(hours=24),
            measured_at__lte=measure.measured_at + timedelta(hours=24)
        ).exclude(id=measure.id).order_by('-measured_at')[:5]
        
        related_serializer = MeteoIndicatorMeasureSummarySerializer(related_measures, many=True)
        
        return Response({
            'measure': serializer.data,
            'related_measures': related_serializer.data,
            'has_media': bool(measure.photo1 or measure.photo2 or measure.audionote or measure.videoclip),
            'has_impact': bool(
                measure.householdsaffected or 
                measure.peopledisplaced or 
                measure.injured or 
                measure.deaths
            ),
        })

    @action(detail=False, methods=['get'])
    def by_observer(self, request):
        """Statistiques par observateur"""
        observer_stats = self.get_queryset().values(
            'observername', 'observerorg'
        ).annotate(
            measure_count=Count('id'),
            validated_count=Count('id', filter=Q(localauthorityvalidated=True)),
            with_photos=Count('id', filter=Q(photo1__isnull=False) | Q(photo2__isnull=False)),
            latest_measure=Max('measured_at')
        ).order_by('-measure_count')[:20]
        
        return Response({
            'top_observers': list(observer_stats)
        })

    @action(detail=False, methods=['get'])
    def validation_pending(self, request):
        """Mesures en attente de validation"""
        pending = self.get_queryset().filter(
            Q(localauthorityvalidated__isnull=True) | Q(localauthorityvalidated=False)
        ).order_by('-measured_at')
        
        serializer = MeteoIndicatorMeasureSummarySerializer(pending, many=True)
        
        return Response({
            'pending_count': pending.count(),
            'measures': serializer.data
        })

    @action(detail=True, methods=['post'])
    def validate_measure(self, request, pk=None):
        """Valider une mesure"""
        measure = self.get_object()
        authority_name = request.data.get('authority_name', '')
        
        measure.localauthorityvalidated = True
        measure.authorityname = authority_name
        measure.save()
        
        return Response({
            'id': measure.id,
            'validated': True,
            'authority_name': authority_name,
            'message': 'Mesure validée avec succès'
        })
    
    @action(detail=True, methods=['get'])
    def with_history(self, request, pk=None):
        """Récupérer une mesure avec son historique d'alertes"""
        result = MeteoMeasureService.get_measure_with_history(pk)
        
        if not result:
            return Response(
                {'error': 'Mesure non trouvée'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        from .history_models import MeteoAlertHistory
        from .serialisers import MeteoAlertHistorySerializer
        
        measure_serializer = self.get_serializer(result['measure'])
        history_serializer = MeteoAlertHistorySerializer(result['alert_history'], many=True)
        
        return Response({
            'measure': measure_serializer.data,
            'alert_history': history_serializer.data,
            'current_alert_level': result['current_level']
        })
    
    @action(detail=True, methods=['post'])
    def close_alerts(self, request, pk=None):
        """Fermer les alertes actives pour une mesure"""
        comment = request.data.get('comment', 'Alertes fermées manuellement')
        user_id = get_user_id(request)
        
        closed_count = MeteoMeasureService.close_alert_history(
            measure_id=pk,
            admin_id=user_id,
            comment=comment
        )
        
        return Response({
            'measure_id': pk,
            'closed_alerts': closed_count,
            'message': f'{closed_count} alerte(s) fermée(s) avec succès'
        })
