"""
Vues pour l'API d'audit logging.
API en lecture seule pour consulter les logs d'audit.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.db.models import Count, Q
from django.utils import timezone
from datetime import timedelta

from .models import AuditLog
from .serializers import (
    AuditLogSerializer,
    AuditLogListSerializer,
    AuditLogStatsSerializer
)
from .filters import AuditLogFilter


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet en lecture seule pour les logs d'audit.

    Endpoints disponibles:
    - GET /starlink_audit_log/ : Liste paginée des logs
    - GET /starlink_audit_log/{id}/ : Détail d'un log
    - GET /starlink_audit_log/stats/ : Statistiques globales
    - GET /starlink_audit_log/user_activity/ : Activité par utilisateur
    - GET /starlink_audit_log/entity_history/ : Historique d'une entité

    Filtres disponibles:
    - action : Type d'action (CREATE, UPDATE, DELETE, etc.)
    - status : Statut (SUCCESS, FAILED)
    - entity_type : Type d'entité
    - entity_id : ID de l'entité
    - username : Nom d'utilisateur
    - user_id : ID de l'utilisateur
    - ip_address : Adresse IP
    - created_at : Date de création
    - period : Période (today, yesterday, last_7_days, etc.)

    Recherche:
    - username, entity_type, entity_id, message

    Tri:
    - created_at, action, status, entity_type
    """

    queryset = AuditLog.objects.all()
    serializer_class = AuditLogSerializer
    filterset_class = AuditLogFilter
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['username', 'entity_type', 'entity_id', 'message', 'ip_address']
    ordering_fields = ['created_at', 'action', 'status', 'entity_type']
    ordering = ['-created_at']

    # Permissions : lecture seule pour tous les utilisateurs authentifiés
    # permission_classes = [IsAuthenticated]

    def get_serializer_class(self):
        """
        Retourne le serializer approprié selon l'action.
        """
        if self.action == 'list':
            return AuditLogListSerializer
        elif self.action == 'stats':
            return AuditLogStatsSerializer
        return AuditLogSerializer

    def list(self, request, *args, **kwargs):
        """
        Liste paginée des logs d'audit avec filtres.
        """
        queryset = self.filter_queryset(self.get_queryset())

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'success': True,
            'count': queryset.count(),
            'results': serializer.data
        })

    def retrieve(self, request, *args, **kwargs):
        """
        Détail d'un log d'audit spécifique.
        """
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            'success': True,
            'data': serializer.data
        })

    @action(detail=False, methods=['get'])
    def stats(self, request):
        """
        Statistiques globales sur les logs d'audit.

        GET /starlink_audit_log/stats/
        GET /starlink_audit_log/stats/?period=last_7_days
        """
        queryset = self.filter_queryset(self.get_queryset())

        # Statistiques de base
        total_logs = queryset.count()

        # Logs par action
        logs_by_action = dict(
            queryset.values('action')
            .annotate(count=Count('id'))
            .values_list('action', 'count')
        )

        # Logs par statut
        logs_by_status = dict(
            queryset.values('status')
            .annotate(count=Count('id'))
            .values_list('status', 'count')
        )

        # Logs par type d'entité (top 10)
        logs_by_entity = dict(
            queryset.values('entity_type')
            .annotate(count=Count('id'))
            .order_by('-count')[:10]
            .values_list('entity_type', 'count')
        )

        # Logs par utilisateur (top 10)
        logs_by_user = dict(
            queryset.exclude(username__isnull=True)
            .values('username')
            .annotate(count=Count('id'))
            .order_by('-count')[:10]
            .values_list('username', 'count')
        )

        # Activités récentes (10 dernières)
        recent_activities = queryset.order_by('-created_at')[:10]
        recent_serializer = AuditLogListSerializer(recent_activities, many=True)

        # Plage de dates
        date_range = {
            'start': queryset.order_by('created_at').first().created_at if queryset.exists() else None,
            'end': queryset.order_by('-created_at').first().created_at if queryset.exists() else None,
        }

        stats_data = {
            'total_logs': total_logs,
            'logs_by_action': logs_by_action,
            'logs_by_status': logs_by_status,
            'logs_by_entity': logs_by_entity,
            'logs_by_user': logs_by_user,
            'recent_activities': recent_serializer.data,
            'date_range': date_range,
        }

        return Response({
            'success': True,
            'stats': stats_data
        })

    @action(detail=False, methods=['get'])
    def user_activity(self, request):
        """
        Activité d'un utilisateur spécifique.

        GET /starlink_audit_log/user_activity/?user_id=42
        GET /starlink_audit_log/user_activity/?username=admin@odeca.com
        """
        user_id = request.query_params.get('user_id')
        username = request.query_params.get('username')

        if not user_id and not username:
            return Response({
                'success': False,
                'error': 'Paramètre user_id ou username requis'
            }, status=status.HTTP_400_BAD_REQUEST)

        queryset = self.get_queryset()

        if user_id:
            queryset = queryset.filter(user_id=user_id)
        elif username:
            queryset = queryset.filter(username__icontains=username)

        # Statistiques utilisateur
        total_actions = queryset.count()
        actions_by_type = dict(
            queryset.values('action')
            .annotate(count=Count('id'))
            .values_list('action', 'count')
        )

        # Dernières activités
        recent_activities = queryset.order_by('-created_at')[:20]
        serializer = AuditLogListSerializer(recent_activities, many=True)

        return Response({
            'success': True,
            'user_id': user_id,
            'username': username,
            'total_actions': total_actions,
            'actions_by_type': actions_by_type,
            'recent_activities': serializer.data
        })

    @action(detail=False, methods=['get'])
    def entity_history(self, request):
        """
        Historique complet d'une entité spécifique.

        GET /starlink_audit_log/entity_history/?entity_type=StarlinkClient&entity_id=123
        """
        entity_type = request.query_params.get('entity_type')
        entity_id = request.query_params.get('entity_id')

        if not entity_type or not entity_id:
            return Response({
                'success': False,
                'error': 'Paramètres entity_type et entity_id requis'
            }, status=status.HTTP_400_BAD_REQUEST)

        queryset = self.get_queryset().filter(
            entity_type=entity_type,
            entity_id=entity_id
        ).order_by('created_at')

        serializer = AuditLogSerializer(queryset, many=True)

        return Response({
            'success': True,
            'entity_type': entity_type,
            'entity_id': entity_id,
            'total_changes': queryset.count(),
            'history': serializer.data
        })

    @action(detail=False, methods=['get'])
    def timeline(self, request):
        """
        Timeline des activités par jour.

        GET /starlink_audit_log/timeline/?days=30
        """
        days = int(request.query_params.get('days', 7))

        start_date = timezone.now() - timedelta(days=days)
        queryset = self.get_queryset().filter(created_at__gte=start_date)

        # Grouper par jour
        timeline_data = []
        for i in range(days):
            date = start_date + timedelta(days=i)
            day_start = date.replace(hour=0, minute=0, second=0, microsecond=0)
            day_end = date.replace(hour=23, minute=59, second=59, microsecond=999999)

            day_logs = queryset.filter(
                created_at__gte=day_start,
                created_at__lte=day_end
            )

            timeline_data.append({
                'date': day_start.date().isoformat(),
                'total': day_logs.count(),
                'by_action': dict(
                    day_logs.values('action')
                    .annotate(count=Count('id'))
                    .values_list('action', 'count')
                )
            })

        return Response({
            'success': True,
            'period': f'{days} days',
            'timeline': timeline_data
        })

    @action(detail=False, methods=['get'])
    def failed_operations(self, request):
        """
        Liste des opérations échouées.

        GET /starlink_audit_log/failed_operations/
        """
        queryset = self.get_queryset().filter(status='FAILED').order_by('-created_at')

        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = AuditLogSerializer(page, many=True)
            return self.get_paginated_response(serializer.data)

        serializer = AuditLogSerializer(queryset, many=True)
        return Response({
            'success': True,
            'count': queryset.count(),
            'results': serializer.data
        })
