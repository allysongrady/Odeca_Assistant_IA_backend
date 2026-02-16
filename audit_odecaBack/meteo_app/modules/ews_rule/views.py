from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import ews_rule
from .serializers import (
    EwsRuleSerializer,
    InsertEwsRuleSerializer
)
from cafe_app.utils import CustomPagination, DynamicExpandMixin
from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count
from meteo_app.modules.ews_parameter.models import ews_parameter
from meteo_app.modules.ews_severity.models import ews_severity
from meteo_app.modules.meteo_weather_stationmeteo.models import MeteoWeatherStationMeteo
from localisation_app.modules.provinces.models import syst_provinces


class EwsRuleViewSet(DynamicExpandMixin, FlexFieldsModelViewSet):
    """
    API pour la gestion des règles EWS (Early Warning System)
    Surveillance en temps réel des seuils par zone/province
    """
    queryset = ews_rule.objects.select_related(
        "parameter_id",
        "severity_id",
        "province_id",
        "station"
    ).all().order_by("rule_id")

    serializer_class_read = EwsRuleSerializer
    serializer_class_write = InsertEwsRuleSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        "parameter_id",
        "severity_id",
        "province_id",
        "station",
        "enabled"
    ]

    search_fields = [
        "parameter_id__label",
        "severity_id__label"
    ]

    ordering_fields = [
        'rule_id',
        'threshold_value',
        'window_minutes',
        'created_at',
        'enabled',
    ]

    ordering = ['-created_at']
    
    def get_queryset(self):
        """
        Surcharge pour ajouter prefetch_related dynamiquement
        """
        queryset = super().get_queryset()
        # Précharger les actions uniquement quand on accède aux données
        return queryset.prefetch_related("actions")

    # ... reste du code inchangé ...

    @action(detail=False, methods=['get'], url_path='surveillance')
    def surveillance(self, request):
        """
        Surveillance en temps réel des seuils actifs
        Retourne les règles actives avec leurs statuts
        """
        active_rules = ews_rule.objects.filter(enabled=True).select_related(
            'parameter_id', 'severity_id', 'station'
        )

        surveillance_data = []
        provinces = syst_provinces.objects.all()

        for province in provinces:
            province_rules = active_rules.filter(province_id=province.PROVINCE_ID)

            rules_summary = []
            for rule in province_rules:
                rules_summary.append({
                    'rule_id': rule.rule_id,
                    'parameter': rule.parameter_id.label if rule.parameter_id else None,
                    'severity': rule.severity_id.label if rule.severity_id else None,
                    'severity_color': rule.severity_id.color if rule.severity_id else None,
                    'operator': rule.operator,
                    'threshold': rule.threshold_value,
                    'window_minutes': rule.window_minutes,
                    'min_duration': rule.min_duration_minutes,
                    'station': rule.station.nom if rule.station else 'Toutes stations',
                })

            surveillance_data.append({
                'province_id': province.PROVINCE_ID,
                'province_name': province.PROVINCE_NAME,
                'active_rules_count': len(rules_summary),
                'rules': rules_summary
            })

        return Response({
            'status': 'success',
            'total_active_rules': active_rules.count(),
            'surveillance_by_province': surveillance_data
        })

    @action(detail=False, methods=['get'], url_path='seuils-par-province')
    def seuils_par_province(self, request):
        """
        Afficher les seuils définis groupés par province
        """
        province_id = request.query_params.get('province_id')

        queryset = ews_rule.objects.select_related(
            'parameter_id', 'severity_id', 'province_id', 'station'
        )

        if province_id:
            queryset = queryset.filter(province_id=province_id)

        result = []
        provinces = syst_provinces.objects.all()

        for province in provinces:
            province_rules = queryset.filter(province_id=province.PROVINCE_ID)

            if province_rules.exists():
                rules_data = []
                for rule in province_rules:
                    rules_data.append({
                        'rule_id': rule.rule_id,
                        'parameter': {
                            'id': rule.parameter_id.parameter_id if rule.parameter_id else None,
                            'code': rule.parameter_id.code if rule.parameter_id else None,
                            'label': rule.parameter_id.label if rule.parameter_id else None,
                            'unit': rule.parameter_id.unit if rule.parameter_id else None,
                        },
                        'severity': {
                            'id': rule.severity_id.severity_id if rule.severity_id else None,
                            'label': rule.severity_id.label if rule.severity_id else None,
                            'color': rule.severity_id.color if rule.severity_id else None,
                        },
                        'threshold': rule.threshold_value,
                        'operator': rule.operator,
                        'aggregation': rule.aggregation,
                        'window_minutes': rule.window_minutes,
                        'min_duration_minutes': rule.min_duration_minutes,
                        'station': rule.station.nom if rule.station else 'Toutes stations',
                        'enabled': rule.enabled,
                        'created_at': rule.created_at,
                    })

                result.append({
                    'province_id': province.PROVINCE_ID,
                    'province_name': province.PROVINCE_NAME,
                    'province_objectif': province.OBJECTIF,
                    'rules_count': len(rules_data),
                    'rules': rules_data
                })

        return Response({
            'status': 'success',
            'count': len(result),
            'data': result
        })

    @action(detail=False, methods=['get'], url_path='seuils-par-parametre')
    def seuils_par_parametre(self, request):
        """
        Afficher les seuils groupés par paramètre météo
        """
        parameter_id = request.query_params.get('parameter_id')

        queryset = ews_rule.objects.select_related(
            'parameter_id', 'severity_id', 'province_id'
        )

        if parameter_id:
            queryset = queryset.filter(parameter_id=parameter_id)

        result = []
        parameters = ews_parameter.objects.all()

        for param in parameters:
            param_rules = queryset.filter(parameter_id=param.parameter_id)

            if param_rules.exists():
                rules_data = []
                for rule in param_rules:
                    rules_data.append({
                        'rule_id': rule.rule_id,
                        'severity': rule.severity_id.label if rule.severity_id else None,
                        'threshold': rule.threshold_value,
                        'operator': rule.operator,
                        'province': rule.province_id.PROVINCE_NAME if rule.province_id else 'Toutes provinces',
                        'enabled': rule.enabled,
                    })

                result.append({
                    'parameter_id': param.parameter_id,
                    'parameter_code': param.code,
                    'parameter_label': param.label,
                    'parameter_unit': param.unit,
                    'rules_count': len(rules_data),
                    'rules': rules_data
                })

        return Response({
            'status': 'success',
            'count': len(result),
            'data': result
        })

    @action(detail=False, methods=['get'], url_path='activer-desactiver')
    def activer_desactiver(self, request):
        """
        Activer ou désactiver une règle par ID
        """
        rule_id = request.query_params.get('rule_id')
        enabled = request.query_params.get('enabled')

        if not rule_id or enabled is None:
            return Response(
                {'status': 'error', 'message': 'Paramètres rule_id et enabled requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            rule = ews_rule.objects.get(rule_id=rule_id)
            rule.enabled = enabled.lower() == 'true'
            rule.save()

            return Response({
                'status': 'success',
                'message': f"Règle {rule_id} {'activée' if rule.enabled else 'désactivée'}"
            })
        except ews_rule.DoesNotExist:
            return Response(
                {'status': 'error', 'message': f'Règle {rule_id} non trouvée'},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=False, methods=['get'], url_path='statistiques')
    def statistiques(self, request):
        """
        Statistiques globales des règles EWS
        """
        total_rules = ews_rule.objects.count()
        active_rules = ews_rule.objects.filter(enabled=True).count()
        inactive_rules = total_rules - active_rules

        severity_stats = ews_rule.objects.values(
            'severity_id__label', 'severity_id__color'
        ).annotate(
            count=Count('rule_id')
        ).order_by('-count')

        parameter_stats = ews_rule.objects.values(
            'parameter_id__code', 'parameter_id__label'
        ).annotate(
            count=Count('rule_id')
        ).order_by('-count')

        province_stats = ews_rule.objects.filter(
            province_id__isnull=False
        ).values(
            'province_id__PROVINCE_NAME'
        ).annotate(
            count=Count('rule_id')
        ).order_by('-count')

        return Response({
            'status': 'success',
            'total_rules': total_rules,
            'active_rules': active_rules,
            'inactive_rules': inactive_rules,
            'taux_activation': round((active_rules / total_rules * 100), 2) if total_rules > 0 else 0,
            'by_severity': list(severity_stats),
            'by_parameter': list(parameter_stats),
            'by_province': list(province_stats),
        })

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return self.serializer_class_write
        return self.serializer_class_read