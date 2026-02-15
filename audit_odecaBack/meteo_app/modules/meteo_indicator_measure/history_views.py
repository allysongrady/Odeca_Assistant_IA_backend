"""
Author: Fixed (final)
description: ViewSet pour l'historique des alertes météo (compat FK nommées *_id)
Date: 2026-02-15
"""

from rest_flex_fields.views import FlexFieldsModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from cafe_app.utils import CustomPagination, DynamicExpandMixin
from .history_models import MeteoAlertHistory
from .serialisers import MeteoAlertHistorySerializer


class MeteoAlertHistoryAPIView(DynamicExpandMixin, FlexFieldsModelViewSet):
    queryset = MeteoAlertHistory.objects.all().order_by('-created_at')
    serializer_class_read = MeteoAlertHistorySerializer
    serializer_class_write = MeteoAlertHistorySerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    pagination_class = CustomPagination

    filterset_fields = [
        'id',
        'indicator_measure_id',
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
        'admin_id',
        'admin_id__profil_id',
        'admin_id__fonction_id',
        'alert_id',
        'meteo_status_action_id',
        'indicator_type_source_id',
        'level',
        'effective_from',
        'effective_to',
        'created_at',
    ]

    permit_list_expands = [
        'indicator_measure_id',
        'province_id',
        'commune_id',
        'zone_id',
        'colline_id',
        'admin_id',
        'admin_id.profil_id',
        'admin_id.fonction_id',
        'alert_id',
        'meteo_status_action_id',
        'indicator_type_source_id',
    ]

    search_fields = [
        'level',
        'comment',
        'province_id__PROVINCE_NAME',
        'commune_id__COMMUNE_NAME',
        'zone_id__ZONE_NAME',
        'colline_id__COLLINE_NAME',
        'admin_id__log_in',
        'admin_id__prenom',
        'admin_id__telephone',
        'admin_id__email_pro',
        'admin_id__profil_id__profil_descr',
        'admin_id__fonction_id__description',
        'alert_id__code',
        'alert_id__label',
        'meteo_status_action_id__label',
        'indicator_type_source_id__label',
        'indicator_measure_id__quality',
    ]

    ordering_fields = ['id', 'created_at', 'effective_from', 'effective_to', 'level']
    ordering = ['-created_at']

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context

    def get_queryset(self):
        qs = super().get_queryset()

        expand_param = (self.request.query_params.get('expand', '') or '').strip()
        if not expand_param:
            return qs

        expand_fields = {x.strip() for x in expand_param.split(',') if x.strip()}

        # Ton serializer supporte expand=zone_id, province_id etc.
        # On select_related uniquement sur les relations réellement présentes dans le model.
        fk_fields = {
            'indicator_measure_id',
            'province_id',
            'commune_id',
            'zone_id',
            'colline_id',
            'admin_id',
            'alert_id',
            'meteo_status_action_id',
            'indicator_type_source_id',
        }

        to_select = [f for f in expand_fields if f in fk_fields]
        if to_select:
            qs = qs.select_related(*to_select)

        # Cas expand imbriqué admin_id.profil_id etc. => select_related admin_id suffit déjà
        return qs

    @action(detail=False, methods=['get'])
    def by_level(self, request):
        stats_qs = self.get_queryset().values('level').annotate(count=Count('id')).order_by('-count')
        return Response({'status': 'success', 'data': list(stats_qs)})

    @action(detail=False, methods=['get'])
    def by_location(self, request):
        province_id = request.query_params.get('province_id')
        commune_id = request.query_params.get('commune_id')
        zone_id = request.query_params.get('zone_id')
        colline_id = request.query_params.get('colline_id')

        qs = self.get_queryset()

        if province_id:
            qs = qs.filter(province_id_id=province_id)
        if commune_id:
            qs = qs.filter(commune_id_id=commune_id)
        if zone_id:
            qs = qs.filter(zone_id_id=zone_id)
        if colline_id:
            qs = qs.filter(colline_id_id=colline_id)

        stats = qs.values(
            'province_id_id',
            'commune_id_id',
            'zone_id_id',
            'colline_id_id',
            'level'
        ).annotate(count=Count('id')).order_by('-count')

        return Response({'status': 'success', 'data': list(stats)})

    @action(detail=False, methods=['get'])
    def active_alerts(self, request):
        qs = self.get_queryset().filter(effective_to__isnull=True)

        page = self.paginate_queryset(qs)
        if page is not None:
            ser = self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)

        ser = self.get_serializer(qs, many=True)
        return Response({'status': 'success', 'count': qs.count(), 'data': ser.data})

    @action(detail=False, methods=['get'])
    def by_measure(self, request):
        measure_id = request.query_params.get('measure_id')
        if not measure_id:
            return Response(
                {'status': 'error', 'message': 'measure_id est requis'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # indicator_measure_id est FK => id brut = indicator_measure_id_id
        qs = self.get_queryset().filter(indicator_measure_id_id=measure_id)

        page = self.paginate_queryset(qs)
        if page is not None:
            ser = self.get_serializer(page, many=True)
            return self.get_paginated_response(ser.data)

        ser = self.get_serializer(qs, many=True)
        return Response({'status': 'success', 'count': qs.count(), 'data': ser.data})

    @action(detail=True, methods=['post'])
    def close_alert(self, request, pk=None):
        from django.utils import timezone

        obj = self.get_object()
        if obj.effective_to is not None:
            return Response(
                {'status': 'error', 'message': 'Cette alerte est déjà fermée.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        obj.effective_to = timezone.now()
        obj.save(update_fields=['effective_to'])

        return Response({
            'status': 'success',
            'id': obj.id,
            'effective_to': obj.effective_to,
            'message': 'Alerte fermée avec succès'
        })