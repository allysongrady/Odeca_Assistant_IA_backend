"""
    Author : franssen <franssen@mediabox.bi>
    description : Viewset pour les stations météo
    date : 2026-02-13
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Q
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .models import MeteoStation
from .serializers import MeteoStationSerializer, InsertMeteoStationSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


class MeteoStationAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoStation.objects.all().order_by('name')
    serializer_class_read = MeteoStationSerializer
    serializer_class_write = InsertMeteoStationSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'name',
        'location',
        'is_active',
    ]

    search_fields = [
        'name',
        'location',
        'description',
    ]

    ordering_fields = [
        'name',
        'id',
        'location',
        'installation_date',
        'created_at',
    ]

    ordering = ['name']

    @action(detail=False, methods=['get'])
    def with_quality_stats(self, request):
        """Retourne les stations avec leurs statistiques de qualité"""
        from meteo_app.modules.meteo_quality_daily.models import MeteoQualityDaily
        
        queryset = self.get_queryset()
        
        stats_data = []
        for station in queryset:
            quality_records = MeteoQualityDaily.objects.filter(station=station)
            
            if quality_records.exists():
                stats = quality_records.aggregate(
                    total_records=Count('id'),
                    avg_quality_score=Count('id', filter=Q(quality_score__gt=0)),
                    good_status_count=Count('id', filter=Q(global_status='BONNE')),
                    medium_status_count=Count('id', filter=Q(global_status='MOYENNE')),
                    bad_status_count=Count('id', filter=Q(global_status='MAUVAISE')),
                )
                
                # Calculer la moyenne réelle du score de qualité
                avg_score = quality_records.aggregate(
                    avg_score=Count('quality_score', filter=Q(quality_score__gt=0))
                )['avg_score'] or 0
                
                if avg_score > 0:
                    total_score = sum(r.quality_score for r in quality_records if r.quality_score > 0)
                    avg_score = total_score / avg_score
            else:
                stats = {
                    'total_records': 0,
                    'avg_quality_score': 0,
                    'good_status_count': 0,
                    'medium_status_count': 0,
                    'bad_status_count': 0,
                }
                avg_score = 0
            
            station_data = MeteoStationSerializer(station).data
            station_data.update({
                'quality_stats': stats,
                'avg_quality_score': round(avg_score, 2) if avg_score else 0,
                'latest_quality_date': quality_records.order_by('-day_date').first().day_date if quality_records.exists() else None
            })
            
            stats_data.append(station_data)
        
        # Trier par score de qualité moyen décroissant
        stats_data.sort(key=lambda x: x['avg_quality_score'], reverse=True)
        
        return Response(stats_data)

    @action(detail=True, methods=['get'])
    def quality_history(self, request, pk=None):
        """Historique de qualité pour une station spécifique"""
        from meteo_app.modules.meteo_quality_daily.models import MeteoQualityDaily
        
        station = self.get_object()
        days = int(request.query_params.get('days', 30))
        
        from django.utils import timezone
        from datetime import timedelta
        
        start_date = timezone.now().date() - timedelta(days=days)
        
        quality_records = MeteoQualityDaily.objects.filter(
            station=station,
            day_date__gte=start_date
        ).order_by('-day_date')
        
        if not quality_records.exists():
            return Response({
                'station': MeteoStationSerializer(station).data,
                'message': 'Aucune donnée de qualité trouvée pour cette période',
                'records': []
            })
        
        # Statistiques pour la période
        stats = quality_records.aggregate(
            avg_quality_score=Count('id', filter=Q(quality_score__gt=0)),
            avg_completeness=Count('id', filter=Q(completeness_packets__gt=0)),
            total_records=Count('id'),
            good_status_count=Count('id', filter=Q(global_status='BONNE')),
            medium_status_count=Count('id', filter=Q(global_status='MOYENNE')),
            bad_status_count=Count('id', filter=Q(global_status='MAUVAISE')),
        )
        
        # Calculer les moyennes réelles
        if stats['avg_quality_score'] > 0:
            total_score = sum(r.quality_score for r in quality_records if r.quality_score > 0)
            stats['avg_quality_score'] = round(total_score / stats['avg_quality_score'], 2)
        else:
            stats['avg_quality_score'] = 0
            
        if stats['avg_completeness'] > 0:
            total_completeness = sum(r.completeness_packets for r in quality_records if r.completeness_packets > 0)
            stats['avg_completeness'] = round(total_completeness / stats['avg_completeness'], 2)
        else:
            stats['avg_completeness'] = 0
        
        # Données détaillées
        records_data = []
        for record in quality_records:
            records_data.append({
                'date': record.day_date,
                'quality_score': record.quality_score,
                'global_status': record.global_status,
                'completeness_packets': record.completeness_packets,
                'valid_measures': record.valid_measures,
                'invalid_measures': record.invalid_measures,
                'precision_level': record.precision_level,
                'notes': record.notes
            })
        
        return Response({
            'station': MeteoStationSerializer(station).data,
            'period': {
                'start_date': start_date,
                'end_date': timezone.now().date(),
                'days': days
            },
            'statistics': stats,
            'records': records_data
        })

    @action(detail=False, methods=['get'])
    def active_stations(self, request):
        """Liste des stations actives (avec des données de qualité récentes)"""
        from meteo_app.modules.meteo_quality_daily.models import MeteoQualityDaily
        
        days = int(request.query_params.get('days', 7))
        from django.utils import timezone
        from datetime import timedelta
        
        start_date = timezone.now().date() - timedelta(days=days)
        
        # Stations avec des données de qualité récentes
        recent_quality = MeteoQualityDaily.objects.filter(
            day_date__gte=start_date
        ).values('station').distinct()
        
        active_station_ids = [item['station'] for item in recent_quality]
        active_stations = self.get_queryset().filter(id__in=active_station_ids)
        
        serializer = self.get_serializer(active_stations, many=True)
        
        return Response({
            'active_stations': serializer.data,
            'total_active': len(active_station_ids),
            'period': f'{days} derniers jours'
        })

    @action(detail=False, methods=['get'])
    def by_location(self, request):
        """Stations groupées par localisation"""
        from django.db.models import Count
        
        stations_by_location = self.get_queryset().values('location').annotate(
            station_count=Count('id'),
            active_count=Count('id', filter=Q(is_active=True))
        ).order_by('location')
        
        return Response(list(stations_by_location))

    @action(detail=True, methods=['post'])
    def toggle_active(self, request, pk=None):
        """Activer/désactiver une station"""
        station = self.get_object()
        station.is_active = not station.is_active
        station.save()
        
        return Response({
            'id': station.id,
            'name': station.name,
            'is_active': station.is_active,
            'message': f"Station {'activée' if station.is_active else 'désactivée'} avec succès"
        })

    def get_serializer_class(self):
        """Sélectionner le serializer approprié selon l'action"""
        if self.action in ['create', 'update', 'partial_update']:
            return self.serializer_class_write
        return self.serializer_class_read