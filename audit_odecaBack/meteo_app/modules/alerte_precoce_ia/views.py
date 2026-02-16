"""
Django REST Framework views for the alert system API
Simplified for Mediabox automatic surveillance
"""
import requests
from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from drf_spectacular.utils import extend_schema
from django.utils import timezone
from django.db import transaction, models

from .models import (
    RiskAssessment, AlertDecision, AlertDiffusion, 
    FeedbackEvent, SurveillanceStatus, AlertRecipient
)
from .serializers import (
  RiskAssessmentSerializer,
    AlertDecisionSerializer, AlertDiffusionSerializer,
    FeedbackEventSerializer, SurveillanceStatusSerializer,
    AlertRecipientSerializer
)
from .auto_analyzer import AutoAnalyzer



class RiskAssessmentViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only access to risk assessments"""
    queryset = RiskAssessment.objects.select_related('observation__station').all()
    serializer_class = RiskAssessmentSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['level', 'zone_id']
    ordering = ['-created_at']


class AlertDecisionViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only access to alert decisions"""
    queryset = AlertDecision.objects.select_related('assessment').all()
    serializer_class = AlertDecisionSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['alert_level', 'should_alert']
    ordering = ['-created_at']


class AlertDiffusionViewSet(viewsets.ReadOnlyModelViewSet):
    """Read-only access to alert diffusions"""
    queryset = AlertDiffusion.objects.select_related('decision__assessment').all()
    serializer_class = AlertDiffusionSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['channel', 'sent']


class FeedbackEventViewSet(viewsets.ModelViewSet):
    """CRUD operations for feedback events"""
    queryset = FeedbackEvent.objects.select_related('decision').all()
    serializer_class = FeedbackEventSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['success', 'channel']


# API endpoints for automatic surveillance

@api_view(['GET'])
def health_check(request):
    """Simple health check endpoint"""
    return Response({'status': 'ok'}, status=status.HTTP_200_OK)


@api_view(['GET'])
def api_info(request):
    """API information and available endpoints"""
    return Response({
        'title': 'Plateforme Nationale d\'Alerte Precoce - Burundi',
        'version': '2.0.0',
        'description': 'API pour l\'analyse automatique des risques d\'inondation via Mediabox',
        'endpoints': {
            'docs': '/api/docs/',
            'schema': '/api/schema/',
            'health': '/api/health/',
            'surveillance_start': '/api/surveillance/start/',
            'surveillance_stop': '/api/surveillance/stop/',
            'surveillance_status': '/api/surveillance/status/',
            'analyze_now': '/api/analyze/',
            'fetch_mediabox': '/api/fetch-mediabox/',
        }
    })


@api_view(['GET', 'POST'])
def surveillance_status(request):
    """Get or update surveillance status"""
    sv_status = SurveillanceStatus.get_status()
    
    if request.method == 'POST':
        action_type = request.data.get('action')
        
        if action_type == 'start':
            interval = request.data.get('interval', 300)
            analyzer = AutoAnalyzer.get_instance()
            analyzer.start(interval=interval)
            sv_status.is_running = True
            sv_status.interval_seconds = interval
            sv_status.save()
            
        elif action_type == 'stop':
            analyzer = AutoAnalyzer.get_instance()
            analyzer.stop()
            sv_status.is_running = False
            sv_status.save()
    
    serializer = SurveillanceStatusSerializer(sv_status)
    return Response(serializer.data)


@api_view(['POST'])
def start_surveillance(request):
    """Start automatic surveillance"""
    interval = request.data.get('interval', 300)  # 5 minutes default
    
    analyzer = AutoAnalyzer.get_instance()
    analyzer.start(interval=interval)
    
    sv_status = SurveillanceStatus.get_status()
    sv_status.is_running = True
    sv_status.interval_seconds = interval
    sv_status.save()
    
    return Response({
        'status': 'started',
        'interval': interval,
        'message': f'Surveillance automatique demarree (intervalle: {interval}s)'
    })


@api_view(['POST'])
def stop_surveillance(request):
    """Stop automatic surveillance"""
    analyzer = AutoAnalyzer.get_instance()
    analyzer.stop()
    
    sv_status = SurveillanceStatus.get_status()
    sv_status.is_running = False
    sv_status.save()
    
    return Response({
        'status': 'stopped',
        'message': 'Surveillance automatique arretee'
    })


@api_view(['GET', 'POST'])
def analyze_now(request):
    """Run immediate analysis on current Mediabox data"""
    try:
        analyzer = AutoAnalyzer.get_instance()
        result = analyzer.analyze_now()
        
        return Response({
            'status': 'success',
            'result': result
        })
    except Exception as e:
        return Response({
            'status': 'error',
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def fetch_mediabox(request):
    """Fetch and display current data from Mediabox API"""
    from .data_providers import fetch_mediabox_data
    
    try:
        data = fetch_mediabox_data()
        return Response({
            'status': 'success',
            'count': len(data),
            'data': data
        })
    except Exception as e:
        return Response({
            'status': 'error',
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
def recent_alerts(request):
    """Get recent alerts"""
    limit = int(request.query_params.get('limit', 10))
    
    alerts = AlertDecision.objects.filter(
        should_alert=True
    ).order_by('-created_at')[:limit]
    
    serializer = AlertDecisionSerializer(alerts, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def dashboard_summary(request):
    """Get dashboard summary"""
    from django.db.models import Count, Avg
    
    # Compteurs
    total_stations = WeatherStation.objects.count()
    total_observations = WeatherObservation.objects.count()
    unprocessed = WeatherObservation.objects.filter(alert_processed=False).count()
    
    # Alertes récentes
    recent_alerts = AlertDecision.objects.filter(
        should_alert=True,
        created_at__date=timezone.now().date()
    ).count()
    
    # Niveaux de risque aujourd'hui
    risk_levels = RiskAssessment.objects.filter(
        created_at__date=timezone.now().date()
    ).values('level').annotate(count=Count('id'))
    
    # Statut surveillance
    sv_status = SurveillanceStatus.get_status()
    
    return Response({
        'stations': total_stations,
        'observations': total_observations,
        'unprocessed': unprocessed,
        'alerts_today': recent_alerts,
        'risk_levels_today': list(risk_levels),
        'surveillance': {
            'is_running': sv_status.is_running,
            'last_check': sv_status.last_check,
            'interval': sv_status.interval_seconds
        }
    })


# Alert Recipient ViewSet
class AlertRecipientViewSet(viewsets.ModelViewSet):
    """CRUD operations for alert recipients"""
    queryset = AlertRecipient.objects.all()
    serializer_class = AlertRecipientSerializer
    permission_classes = [AllowAny]
    filterset_fields = ['is_active']
    search_fields = ['name', 'phone', 'email']


# Sending endpoints
@api_view(['POST'])
def send_pending_alerts(request):
    """Send all pending alert diffusions"""
    from .senders import AlertSenderService
    
    limit = int(request.data.get('limit', 100))
    
    sender = AlertSenderService()
    result = sender.send_pending_diffusions(limit=limit)
    
    return Response(result)


@api_view(['POST'])
def send_single_diffusion(request, diffusion_id):
    """Send a single diffusion"""
    from .senders import AlertSenderService
    from .model import AlertDiffusion
    
    try:
        diffusion = AlertDiffusion.objects.get(id=diffusion_id)
    except AlertDiffusion.DoesNotExist:
        return Response({'error': 'Diffusion not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Get recipients
    recipients = request.data.get('recipients', [])
    
    sender = AlertSenderService()
    result = sender.send_alert(diffusion, recipients)
    
    return Response(result)


@api_view(['GET'])
def sending_status(request):
    """Get sending status summary"""
    from django.db.models import Count
    
    total = AlertDiffusion.objects.count()
    sent = AlertDiffusion.objects.filter(sent=True).count()
    pending = AlertDiffusion.objects.filter(sent=False).count()
    
    by_channel = AlertDiffusion.objects.values('channel').annotate(
        total=Count('id'),
        sent=Count('sent', filter=models.Q(sent=True))
    )
    
    return Response({
        'total': total,
        'sent': sent,
        'pending': pending,
        'by_channel': list(by_channel)
    })


@api_view(['GET'])
def system_logs(request):
    """Get system logs"""
    from .model import SystemLog
    
    limit = int(request.query_params.get('limit', 100))
    level = request.query_params.get('level')
    module = request.query_params.get('module')
    zone_id = request.query_params.get('zone_id')
    
    logs = SystemLog.objects.all()
    
    if level:
        logs = logs.filter(level=level)
    if module:
        logs = logs.filter(module=module)
    if zone_id:
        logs = logs.filter(zone_id=zone_id)
    
    logs = logs.order_by('-timestamp')[:limit]
    
    data = [{
        'id': log.id,
        'timestamp': log.timestamp.isoformat(),
        'level': log.level,
        'module': log.module,
        'message': log.message,
        'zone_id': log.zone_id,
        'details': log.details
    } for log in logs]
    
    return Response({
        'count': len(data),
        'results': data
    })
