from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Avg, Count, Q
from django.utils import timezone
from datetime import datetime, timedelta
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoQualityDaily
from .serializers import (
    MeteoQualityDailySerializer, 
    InsertMeteoQualityDailySerializer,
    MeteoQualityDailySummarySerializer,
    MeteoQualityDailyStatsSerializer
)
from meteo_app.modules.meteo_station.serializers import MeteoStationSerializer
from meteo_app.modules.meteo_statut.serializers import MeteoStatutSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoQualityDailyAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoQualityDaily.objects.all().order_by('-day_date', 'station')
    serializer_class_read = MeteoQualityDailySerializer
    serializer_class_write = InsertMeteoQualityDailySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'station',
        'statut',
        'day_date',
        'global_status',
        'precision_level',
        'quality_score',
    ]

    permit_list_expands = [
        'station',
        'statut',
    ]

    search_fields = [
        'station__name',
        'statut__label',
        'notes',
        'global_status',
        'precision_level',
    ]

    ordering_fields = [
        'day_date',
        'quality_score',
        'completeness_packets',
        'valid_measures',
        'computed_at',
    ]

    ordering = ['-day_date', '-quality_score']

    @action(detail=False, methods=['get'])
    def by_date_range(self, request):
        """Récupérer les données qualité pour une plage de dates"""
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        
        if not start_date or not end_date:
            return Response(
                {'error': 'start_date et end_date sont requis'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
            end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
        except ValueError:
            return Response(
                {'error': 'Format de date invalide. Utilisez YYYY-MM-DD'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        queryset = self.get_queryset().filter(
            day_date__gte=start_date,
            day_date__lte=end_date
        )
        
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def latest_by_station(self, request):
        """Dernier enregistrement de qualité par station"""
        station_id = request.query_params.get('station_id')
        
        if station_id:
            queryset = self.get_queryset().filter(station_id=station_id)
        else:
            queryset = self.get_queryset()
        
        # Obtenir le dernier enregistrement par station
        latest_records = {}
        for record in queryset:
            if record.station_id not in latest_records or record.day_date > latest_records[record.station_id].day_date:
                latest_records[record.station_id] = record
        
        records = list(latest_records.values())
        records.sort(key=lambda x: x.quality_score, reverse=True)
        
        serializer = MeteoQualityDailySummarySerializer(records, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Statistiques agrégées sur la qualité des données"""
        days = int(request.query_params.get('days', 30))
        start_date = timezone.now().date() - timedelta(days=days)
        
        queryset = self.get_queryset().filter(day_date__gte=start_date)
        
        # Statistiques globales
        stats = queryset.aggregate(
            avg_quality_score=Avg('quality_score'),
            avg_completeness=Avg('completeness_packets'),
            total_records=Count('id'),
            good_status_count=Count('id', filter=Q(global_status='BONNE')),
            medium_status_count=Count('id', filter=Q(global_status='MOYENNE')),
            bad_status_count=Count('id', filter=Q(global_status='MAUVAISE')),
        )
        
        # Statistiques par station
        station_stats = queryset.values('station__name', 'station__station_id').annotate(
            avg_quality_score=Avg('quality_score'),
            avg_completeness=Avg('completeness_packets'),
            record_count=Count('id'),
            good_status_count=Count('id', filter=Q(global_status='BONNE')),
            medium_status_count=Count('id', filter=Q(global_status='MOYENNE')),
            bad_status_count=Count('id', filter=Q(global_status='MAUVAISE')),
        ).order_by('-avg_quality_score')
        
        # Évolution temporelle
        daily_stats = queryset.values('day_date').annotate(
            avg_quality_score=Avg('quality_score'),
            avg_completeness=Avg('completeness_packets'),
            station_count=Count('station', distinct=True),
        ).order_by('day_date')
        
        return Response({
            'global_stats': stats,
            'station_stats': list(station_stats),
            'daily_evolution': list(daily_stats),
            'period': {
                'start_date': start_date,
                'end_date': timezone.now().date(),
                'days': days
            }
        })

    @action(detail=False, methods=['get'])
    def quality_alerts(self, request):
        """Alertes de qualité (stations avec mauvaise qualité)"""
        threshold = float(request.query_params.get('threshold', 60.0))
        days = int(request.query_params.get('days', 7))
        
        start_date = timezone.now().date() - timedelta(days=days)
        
        queryset = self.get_queryset().filter(
            day_date__gte=start_date,
            quality_score__lt=threshold
        ).order_by('quality_score')
        
        # Grouper par station pour identifier les stations problématiques
        problem_stations = {}
        for record in queryset:
            if record.station_id not in problem_stations:
                problem_stations[record.station_id] = {
                    'station': f"{record.station.station_id} - {record.station.name}",
                    'records': [],
                    'avg_score': 0,
                    'consecutive_days': 0
                }
            problem_stations[record.station_id]['records'].append({
                'date': record.day_date,
                'score': record.quality_score,
                'status': record.global_status,
                'notes': record.notes
            })
        
        # Calculer les statistiques par station
        for station_id, data in problem_stations.items():
            records = data['records']
            if records:
                data['avg_score'] = sum(r['score'] for r in records) / len(records)
                data['consecutive_days'] = len(records)
        
        # Trier par score moyen croissant
        sorted_stations = sorted(
            problem_stations.items(), 
            key=lambda x: x[1]['avg_score']
        )
        
        return Response({
            'threshold': threshold,
            'period': f'{days} derniers jours',
            'problem_stations': dict(sorted_stations),
            'total_problem_stations': len(problem_stations)
        })

    @action(detail=True, methods=['post'])
    def recalculate_quality(self, request, pk=None):
        """Recalculer le score de qualité pour un enregistrement spécifique"""
        record = self.get_object()
        
        # Logique de recalcul basée sur la formule:
        # 40% Complétude + 30% Ponctualité + 30% Précision
        
        completeness_score = record.completeness_packets if record.completeness_packets else 0
        
        # Score de ponctualité (basé sur les slots à temps)
        total_slots = record.on_time_slots + record.delayed_slots + record.critical_slots
        if total_slots > 0:
            punctuality_score = (record.on_time_slots / total_slots) * 100
        else:
            punctuality_score = 0
        
        # Score de précision (basé sur les mesures valides)
        total_measures = record.valid_measures + record.invalid_measures
        if total_measures > 0:
            precision_score = (record.valid_measures / total_measures) * 100
        else:
            precision_score = 0
        
        # Score global pondéré
        record.quality_score = (
            completeness_score * 0.4 + 
            punctuality_score * 0.3 + 
            precision_score * 0.3
        )
        
        # Mettre à jour le statut global
        if record.quality_score >= 85:
            record.global_status = 'BONNE'
        elif record.quality_score >= 60:
            record.global_status = 'MOYENNE'
        else:
            record.global_status = 'MAUVAISE'
        
        # Mettre à jour le niveau de précision
        if precision_score >= 90:
            record.precision_level = 'HAUTE'
        elif precision_score >= 70:
            record.precision_level = 'MOYENNE'
        else:
            record.precision_level = 'FAIBLE'
        
        record.computed_at = timezone.now()
        record.save()
        
        serializer = self.get_serializer(record)
        return Response(serializer.data)

    def get_serializer_class(self):
        """Sélectionner le serializer approprié selon l'action"""
        if self.action == 'statistics':
            return MeteoQualityDailyStatsSerializer
        elif self.action == 'latest_by_station':
            return MeteoQualityDailySummarySerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return self.serializer_class_write
        return self.serializer_class_read